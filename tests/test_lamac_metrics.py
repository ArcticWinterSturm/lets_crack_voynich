import re
import sys
import time
import zlib
import pytest
import datetime
from pool import lamac_api
from pool import lamac_view
from pool import lamac_metrics
from pool import lamac_dashboard
from pool.lamac_view import StoreView
from pool.lamac_metrics import CoreTime

CORES = "voynich_core_10min"
TOTAL = "voynich_core_10min_total"


class FakeMetricsApi:
    """rfox_api's metrics in memory: points per metric, filtered and ordered as the server does; every call recorded."""

    def __init__(self, points: dict[str, list[tuple[float, float, str | None]]], hosts: list[str] | None = None):
        self.points = {name: [{"timestamp": ts, "value": v, "tags": {"host": h} if h else None} for ts, v, h in rows] for name, rows in points.items()}
        self.hosts = hosts or []
        self.calls = []

    def kv_get(self, key):
        return self.hosts if key == "voynich/hosts" else None

    def kv_values(self, prefix):
        return {}

    def checkpoint_jobs(self):
        return []

    def priority(self):
        return {"topics": ["cpu"], "pomalu": [], "skip": []}

    def matching(self, name, tags):
        return sorted((p for p in self.points.get(name, []) if all((p["tags"] or {}).get(k) == v for k, v in (tags or {}).items())), key=lambda p: p["timestamp"])

    def metric_values(self, name, since=None, tags=None, limit=1000):
        self.calls.append(("values", name, since, tags))
        return [p for p in self.matching(name, tags) if since is None or p["timestamp"] >= since][:limit]

    def metric_latest(self, name, tags=None):
        self.calls.append(("latest", name, tags))
        found = self.matching(name, tags)
        return found[-1] if found else None

    def call(self, method, path, body=None):
        self.calls.append((method, path))
        name = path.split("/")[2]
        self.points.setdefault(name, []).extend(body)


@pytest.fixture(autouse=True)
def fresh_pool_cache():
    lamac_view.pool_core_time.cache_clear()
    yield
    lamac_view.pool_core_time.cache_clear()


def points(*rows):
    return [{"timestamp": ts, "value": v} for ts, v in rows]


def test_increase_since_the_last_point_before_the_day_and_ticks_from_the_window():
    core = lamac_metrics.core_time_of(points((100, 10), (700, 12), (1300, 15), (1900, 15)), since=1000, start=500, before_first=None)
    assert core == CoreTime(total=15, today=3, ticks=[(700, 2), (1300, 3), (1900, 0)])


def test_a_series_born_in_the_window_counts_whole_one_silent_across_it_loses_its_first_tick():
    born = lamac_metrics.core_time_of(points((1300, 4), (1900, 6)), since=1000, start=500, before_first=0.0)
    silent = lamac_metrics.core_time_of(points((1300, 4), (1900, 6)), since=1000, start=500, before_first=None)
    assert born == CoreTime(total=6, today=6, ticks=[(1300, 4), (1900, 2)])
    assert silent == CoreTime(total=6, today=2, ticks=[(1900, 2)])


def test_read_core_time_one_range_request_and_one_per_silent_or_unanchored_host():
    api = FakeMetricsApi({CORES: [
        (-5000, 1, "vps"),
        (400, 20, "rpi5"), (700, 23, "rpi5"), (1300, 26, "rpi5"),
        (1300, 2, "kamos1"), (1900, 4, "kamos1"),
    ]})
    got = lamac_metrics.read_core_time(api, ["rpi5", "vps", "t14"], since=1000, start=600)
    assert list(got) == ["rpi5", "vps", "kamos1"]
    assert got["rpi5"] == CoreTime(total=26, today=3, ticks=[(700, 3), (1300, 3)])
    assert got["vps"] == CoreTime(total=1, today=0, ticks=[])
    assert got["kamos1"] == CoreTime(total=4, today=4, ticks=[(1300, 2), (1900, 2)])
    assert api.calls == [
        ("values", CORES, 600 - lamac_metrics.BASELINE_MARGIN, None),
        ("latest", CORES, {"host": "vps"}),
        ("latest", CORES, {"host": "t14"}),
        ("values", CORES, 0, {"host": "kamos1"}),
    ]


def test_pool_is_one_request_when_a_point_precedes_the_day():
    api = FakeMetricsApi({TOTAL: [(-300, 30, None), (300, 33, None), (900, 36, None)]})
    assert lamac_metrics.read_pool_core_time(api, since=0) == CoreTime(total=36, today=6, ticks=[(300, 3), (900, 3)])
    assert len(api.calls) == 1


def test_pool_without_any_point_is_none():
    assert lamac_metrics.read_pool_core_time(FakeMetricsApi({}), since=0) is None


def test_hourly_cores_are_core_hours_of_the_ticks_in_each_hour():
    ticks = [(10, 6), (610, 6), (3599, 6), (3600, 3), (9000, 6)]
    assert lamac_metrics.hourly_cores(ticks, [0, 3600]) == [3.0, 0.5]


def today_points() -> dict:
    day = lamac_metrics.midnight()
    return {
        CORES: [(day - 300, 60, "rpi5"), (day + 300, 63, "rpi5"), (day + 900, 66, "rpi5"), (day + 300, 12, "kamos1")],
        TOTAL: [(day - 300, 60, None), (day + 300, 75, None), (day + 900, 78, None)],
    }


def test_metrics_cli_shows_core_hours_today_per_host_and_the_pool(capsys):
    api = FakeMetricsApi(today_points(), hosts=["kamos1"])
    lamac_api.show_core_time(api)
    assert capsys.readouterr().out.splitlines() == [
        "core time: one core busy for 10 minutes = 1, core-hours = value / 6",
        "host              core-10min  core-hours  core-h today  ticks today",
        "rpi5                      66        11.0           1.0            2",
        "kamos1                    12         2.0           2.0            1",
        "total                     78        13.0           3.0            3",
    ]


def test_metrics_cli_flags_a_pool_total_that_differs_from_the_hosts(capsys):
    day = lamac_metrics.midnight()
    lamac_api.show_core_time(FakeMetricsApi({CORES: [(day + 60, 12, "vps")], TOTAL: [(day + 60, 9, None)]}))
    assert capsys.readouterr().out.splitlines()[-1] == "total                      9         1.5           1.5            1  (hosts sum 12)"


def test_metrics_cli_without_any_report(capsys):
    lamac_api.show_core_time(FakeMetricsApi({}))
    assert capsys.readouterr().out.splitlines()[-1] == "no core time reported yet"


def view_with(api, machines=None) -> StoreView:
    """Every machine's beat's running jobs also as in-flight records with a heartbeat (the count the pages show)."""
    counts = {"ceka": 0, "bezi": 0, "vysledky": 0, "dlq": 0}
    inflight = {f"{host}_job{i}": {"host": host, "receipt": f"{host}{i}"} for host, beat in (machines or {}).items() for i in range(beat["running"])}
    return StoreView(api=api, counts=counts, statuses={}, machines=machines or {}, inflight=inflight, heartbeats=dict.fromkeys(inflight, 1.0), waiting=[], in_flight=[])


def chart_hours_at_13_30() -> list[float]:
    return lamac_metrics.chart_hours(datetime.datetime(2026, 10, 15, 13, 30).timestamp())


def test_chart_has_one_group_per_host_hour_labels_and_whole_core_ticks():
    hours = chart_hours_at_13_30()
    series = {"rpi5": [3.0] * 24, "vps": [0.0] * 23 + [4.0]}
    svg = lamac_dashboard.cores_chart_svg(series, hours, {"rpi5": 0, "vps": 1})
    assert re.findall(r'<g class="host s(\d)" data-host="(\w+)">', svg) == [("0", "rpi5"), ("1", "vps")]
    assert re.findall(r'text-anchor="middle">(\d\d)<', svg) == ["15", "18", "21", "00", "03", "06", "09", "12"]
    assert re.findall(r'text-anchor="end">([\d,]+)<', svg) == ["0", "2", "4", "6", "8"]
    vps = svg.split('data-host="vps">')[1].split("</g>")[0]
    assert vps.count("<path") == 1 and 'class="running"' in vps
    assert "13:00–14:00: rpi5 3.0 · vps 4.0 · total 7.0 cores" in svg


def test_axis_step_is_round_and_covers_the_peak():
    assert lamac_dashboard.axis_step(0) == (1.0, 1.0)
    assert lamac_dashboard.axis_step(7) == (2.0, 8.0)
    assert lamac_dashboard.axis_step(23) == (5.0, 25.0)


def test_dashboard_section_table_total_and_chart(monkeypatch):
    api = FakeMetricsApi(today_points())
    machines = {"rpi5": {"running": 3, "slots": 4, "available_mb": 2048, "time": time.time(), "nice": 10}}
    view = view_with(api, machines)
    monkeypatch.setattr(lamac_view, "store", lambda: view)
    html = lamac_dashboard.core_time_html(view, lamac_dashboard.pool_hosts(view))
    assert html.startswith("<section><h2>Core time</h2>")
    assert '<tr class=""><td>rpi5</td><td class="num">3</td><td class="num">1.0</td><td class="num">11.0</td></tr>' in html
    assert '<td>kamos1</td><td class="num">–</td>' in html
    assert '<tr class="total"><td>total</td><td class="num">3</td><td class="num">3.0</td><td class="num">13.0</td></tr>' in html
    assert html.count('<g class="host') == 2 and "<svg" in html and "<script" not in html


def test_dashboard_section_says_nothing_yet_and_vanishes_when_the_api_fails(monkeypatch):
    view = view_with(FakeMetricsApi({}))
    monkeypatch.setattr(lamac_view, "store", lambda: view)
    assert "no metrics yet" in lamac_dashboard.core_time_html(view, ["rpi5"])

    class DownApi(FakeMetricsApi):
        def metric_values(self, name, since=None, tags=None, limit=1000):
            raise OSError("down")

    view = view_with(DownApi({}))
    monkeypatch.setattr(lamac_view, "store", lambda: view)
    assert lamac_dashboard.core_time_html(view, ["rpi5"]) == ""


QUEUE = lamac_metrics.METRIC_QUEUE
COUNTS = {"ceka": 30, "bezi": 4, "vysledky": 2, "dlq": 0, "topics": {"sito": {"visible": 20, "in_flight": 4}, "hruba": {"visible": 10, "in_flight": 0}}}


def test_queue_snapshot_is_one_set_values_request_and_waits_a_minute(tmp_path):
    api = FakeMetricsApi({})
    stamp = tmp_path / "dash.html.queue_stamp"
    assert lamac_metrics.record_queue(api, COUNTS, stamp, 1000.0)
    assert api.calls == [("POST", f"/metrics/{QUEUE}/set_values")]
    assert api.points[QUEUE] == [
        {"timestamp": 1000.0, "value": 20, "tags": {"topic": "sito"}},
        {"timestamp": 1000.0, "value": 10, "tags": {"topic": "hruba"}},
        {"timestamp": 1000.0, "value": 4, "tags": {"topic": "in_flight"}},
        {"timestamp": 1000.0, "value": 2, "tags": {"topic": "results"}},
    ]

    assert not lamac_metrics.record_queue(api, COUNTS, stamp, 1059.0)
    assert lamac_metrics.record_queue(api, COUNTS, stamp, 1060.0)
    assert len(api.calls) == 2 and float(stamp.read_text()) == 1060.0


def test_failed_snapshot_leaves_the_stamp(tmp_path):
    class DownApi(FakeMetricsApi):
        def call(self, method, path, body=None):
            raise OSError("down")

    stamp = tmp_path / "stamp"
    with pytest.raises(OSError):
        lamac_metrics.record_queue(DownApi({}), COUNTS, stamp, 1000.0)
    assert not stamp.exists()


def test_queue_buckets_average_snapshots_a_missing_topic_is_zero_an_empty_bucket_has_no_line():
    starts = [0.0, 600.0, 1200.0]
    pts = [
        *lamac_metrics.queue_points(COUNTS, 10),
        *lamac_metrics.queue_points({**COUNTS, "bezi": 8, "topics": {"sito": {"visible": 40}}}, 70),
        *lamac_metrics.queue_points(COUNTS, 1300),
    ]
    waiting, in_flight = lamac_metrics.queue_buckets(pts, starts)
    assert waiting == {"sito": [30.0, 0.0, 20.0], "hruba": [5.0, 0.0, 10.0]}
    assert in_flight == [6.0, None, 4.0]


def bucket_starts_at_13_30() -> list[float]:
    return lamac_metrics.queue_bucket_starts(datetime.datetime(2026, 10, 15, 13, 30).timestamp())


def test_queue_chart_has_one_group_per_topic_and_the_in_flight_line():
    starts = bucket_starts_at_13_30()
    assert len(starts) == 144
    n = len(starts)
    waiting = {"sito": [20.0] * n, "hruba": [0.0] * (n - 1) + [10.0]}
    in_flight = [None] * 10 + [4.0] * (n - 10)
    svg = lamac_dashboard.queue_chart_svg(waiting, in_flight, starts, {"sito": 0, "hruba": 1})
    assert re.findall(r'<g class="topic s(\d)" data-topic="(\w+)">', svg) == [("0", "sito"), ("1", "hruba")]
    line = re.search(r'<path class="inflight" d="([^"]*)"', svg).group(1)
    assert line.count("M") == 1 and line.count("L") == n - 11
    assert re.findall(r'text-anchor="middle">(\d\d)<', svg) == ["15", "18", "21", "00", "03", "06", "09", "12"]
    assert re.findall(r'text-anchor="end">([^<]+)<', svg)[-1] == "jobs"
    assert "13:30: waiting 30 (sito 20 · hruba 10) · in flight 4" in svg
    assert "13:40: nothing recorded" in svg


def test_queue_section_from_recorded_snapshots(monkeypatch, tmp_path):
    api = FakeMetricsApi({})
    now = time.time()
    lamac_metrics.record_queue(api, {**COUNTS, "topics": {**COUNTS["topics"], "skipped": {"visible": 3}}}, tmp_path / "s", now - 120)
    html = lamac_dashboard.queue_chart_html(view_with(api))
    assert html.startswith('<section><h2>Queue over time</h2><p class="switch"')
    assert html.count('<g class="topic') == 3 and 'class="inflight"' in html
    assert ">sito<" in html and ">hruba<" in html and ">skipped<" in html and "in flight</span>" in html
    start = lamac_metrics.queue_bucket_starts(now)[0]
    assert api.calls[-2:] == [("values", QUEUE, start, None), ("values", FAMILY, start, None)]


def test_queue_section_says_nothing_yet_and_vanishes_when_the_api_fails(monkeypatch):
    assert "nothing recorded yet" in lamac_dashboard.queue_chart_html(view_with(FakeMetricsApi({})))

    class DownApi(FakeMetricsApi):
        def metric_values(self, name, since=None, tags=None, limit=1000):
            raise OSError("down")

    assert lamac_dashboard.queue_chart_html(view_with(DownApi({}))) == ""


def run_generator(monkeypatch, tmp_path, api, *flags) -> str:
    view = view_with(api)
    view.counts = COUNTS
    monkeypatch.setattr(lamac_view, "store", lambda: view)
    monkeypatch.setattr(lamac_dashboard, "SUMMARY_CACHE", tmp_path / "summaries.json")
    out = tmp_path / "dash.html"
    monkeypatch.setattr(sys, "argv", ["lamac_dashboard.py", "--out", str(out), *flags])
    lamac_dashboard.main()
    return out.read_text(encoding="utf-8")


def test_generator_records_by_default_and_not_with_no_record_queue(monkeypatch, tmp_path):
    api = FakeMetricsApi({})
    run_generator(monkeypatch, tmp_path, api, "--no-record-queue")
    assert not any(c[0] == "POST" for c in api.calls) and not (tmp_path / "dash.html.queue_stamp").exists()

    page = run_generator(monkeypatch, tmp_path, api)
    assert [c for c in api.calls if c[0] == "POST"] == [("POST", f"/metrics/{QUEUE}/set_values"), ("POST", f"/metrics/{FAMILY}/set_values")]
    assert (tmp_path / "dash.html.queue_stamp").exists() and (tmp_path / "dash.html.queue_family_stamp").exists()
    assert page.count('<g class="topic') == 2 and page.count('<g class="family') == 1


def test_failed_write_is_a_notice_and_the_page_still_renders(monkeypatch, tmp_path):
    class DownApi(FakeMetricsApi):
        def call(self, method, path, body=None):
            raise OSError("connection refused")

        def metric_values(self, name, since=None, tags=None, limit=1000):
            raise OSError("connection refused")

    page = run_generator(monkeypatch, tmp_path, DownApi({}))
    assert '<p class="notice">queue over time not recorded: connection refused · queue by family not recorded: connection refused</p>' in page
    assert "<h2>Queue over time</h2>" not in page and "<h2>Machines</h2>" in page


FAMILY = lamac_metrics.METRIC_QUEUE_FAMILY
BUCKET = lamac_metrics.QUEUE_BUCKET


def test_family_snapshot_is_one_set_values_request_with_the_families_left_and_their_total(tmp_path):
    api = FakeMetricsApi({})
    stamp = tmp_path / "dash.html.queue_family_stamp"
    assert lamac_metrics.record_queue_families(api, {"solverkolo": 120, "hruba_s3c_plant": 0, "verdict": 3}, stamp, 10 * BUCKET + 5)
    assert api.calls == [("POST", f"/metrics/{FAMILY}/set_values")]
    assert api.points[FAMILY] == [
        {"timestamp": 10 * BUCKET + 5, "value": 120, "tags": {"family": "solverkolo"}},
        {"timestamp": 10 * BUCKET + 5, "value": 3, "tags": {"family": "verdict"}},
        {"timestamp": 10 * BUCKET + 5, "value": 123, "tags": {"family": lamac_metrics.FAMILY_TOTAL}},
    ]


def test_family_snapshot_once_per_bucket_and_an_empty_one_still_marks_it(tmp_path):
    api = FakeMetricsApi({})
    stamp = tmp_path / "stamp"
    assert lamac_metrics.record_queue_families(api, {"verdict": 3}, stamp, 10 * BUCKET + 5)
    assert not lamac_metrics.record_queue_families(api, {"verdict": 3}, stamp, 11 * BUCKET - 1)
    assert lamac_metrics.record_queue_families(api, {}, stamp, 11 * BUCKET)
    assert len(api.calls) == 2 and api.points[FAMILY][-1] == {"timestamp": 11 * BUCKET, "value": 0, "tags": {"family": lamac_metrics.FAMILY_TOTAL}}


def test_failed_family_snapshot_leaves_the_stamp(tmp_path):
    class DownApi(FakeMetricsApi):
        def call(self, method, path, body=None):
            raise OSError("down")

    stamp = tmp_path / "stamp"
    with pytest.raises(OSError):
        lamac_metrics.record_queue_families(DownApi({}), {"verdict": 3}, stamp, 1000.0)
    assert not stamp.exists()


def test_family_buckets_average_a_missing_family_is_zero_the_total_only_marks_the_bucket():
    starts = [0.0, 600.0, 1200.0]
    pts = [
        *lamac_metrics.family_points({"solverkolo": 100, "verdict": 3}, 10),
        *lamac_metrics.family_points({"solverkolo": 80}, 70),
        *lamac_metrics.family_points({}, 1300),
    ]
    left, recorded = lamac_metrics.family_buckets(pts, starts)
    assert left == {"solverkolo": [90.0, 0.0, 0.0], "verdict": [1.5, 0.0, 0.0]}
    assert recorded == [True, False, True]


def family_api(families: dict[str, int], times: list[float]) -> FakeMetricsApi:
    api = FakeMetricsApi({})
    for moment in times:
        api.points.setdefault(FAMILY, []).extend(lamac_metrics.family_points(families, moment))
    return api


def twelve_families() -> dict[str, int]:
    names = [f.id for f in lamac_dashboard.load_registry().values()][:12]
    return {name: 100 * (i + 1) for i, name in enumerate(names)}


def test_family_chart_shows_the_nine_largest_by_their_titles_and_the_rest_as_other():
    families = twelve_families()
    now = time.time()
    html = lamac_dashboard.queue_chart_html(view_with(family_api(families, [now - 60])))
    view = html.split('data-view="family">')[1]
    groups = re.findall(r'<g class="family s(\d)" data-family="([^"]+)">', view)
    largest = sorted(families, key=lambda f: -families[f])[:9]
    assert [name for _, name in groups] == [*largest, "other"]
    slots = [int(slot) for slot, _ in groups]
    assert slots[-1] == 9 and len(set(slots[:-1])) == 9 and max(slots[:-1]) <= 8
    for name in largest:
        assert f"{lamac_dashboard.family_title(name)}</span>" in view
    assert "other (3 families)</span>" in view
    assert "recorded by family since" in view


def test_family_colours_follow_the_name_not_the_rank():
    alone = lamac_dashboard.family_slots(["solverkolo"])
    assert alone == {"solverkolo": zlib.crc32(b"solverkolo") % 9}
    names = list(twelve_families())[:9]
    assert lamac_dashboard.family_slots(names) == lamac_dashboard.family_slots(list(reversed(names)))
    with pytest.raises(ValueError):
        lamac_dashboard.family_slots(list(twelve_families()))


def test_family_chart_says_so_while_nothing_is_recorded_and_when_the_read_fails():
    html = lamac_dashboard.queue_chart_html(view_with(FakeMetricsApi({})))
    assert "nothing recorded yet" in html and "nothing recorded by family yet" in html

    class FamilyDown(FakeMetricsApi):
        def metric_values(self, name, since=None, tags=None, limit=1000):
            if name == FAMILY:
                raise OSError("down")
            return super().metric_values(name, since, tags, limit)

    assert "by family: the metrics did not answer (down)" in lamac_dashboard.queue_chart_html(view_with(FamilyDown({})))


def test_queue_section_has_the_switch_both_views_and_shows_by_topic_without_a_choice():
    html = lamac_dashboard.queue_chart_html(view_with(FakeMetricsApi({})))
    assert '<button type="button" data-queue-view="topic">by topic</button><button type="button" data-queue-view="family">by family</button>' in html
    assert html.count('<div class="queue-view" data-view="topic">') == 1 and html.count('<div class="queue-view" data-view="family">') == 1
    assert '.queue-view[data-view="family"], :root[data-queue="family"] .queue-view[data-view="topic"] { display: none; }' in lamac_dashboard.CSS
    script = lamac_dashboard.PAGE_SCRIPT
    assert 'let queueView = "topic"; try { if (localStorage.getItem("queue-view") === "family") queueView = "family"; } catch {}' in script
    assert 'try { localStorage.setItem("queue-view", b.dataset.queueView); } catch {}' in script
    assert "replaceWith(fresh); showQueue(document.documentElement.dataset.queue);" in script


def test_axis_labels_from_ten_thousand_on_are_short_enough_for_the_margin():
    _, grid = lamac_dashboard.y_axis(43_000, "jobs")
    assert re.findall(r'text-anchor="end">([^<]+)<', grid) == ["0", "10k", "20k", "30k", "40k", "50k", "jobs"]
