import re
import gzip
import json
import time
import pytest
import lamac_prehled
import lamac_dashboard
from lamac_prehled import Row
from lamac_dashboard import Summaries
from lamac_prehled import StoreView

ROSETTA_STATUS = "f66r_k2_c23_1of625 @vps  f66r 17/26 words manuscript ykeischem  66%  0.00 tahů/s  zbývá 7 min  běží 10 min  17:00:00\n"
FINGERPRINT_STATUS = "sitostav_fp1_fs_0of8_ofr @rpi5  sitostav 1/3644 k4 twin below whole  5%  2.448 conf/s  left 68 min  running 4 min  17:16:42\n"


class FakeApi:
    """The store's reads the page makes, in memory; the store's checkpoints as gzipped blobs, every read counted."""

    def __init__(self, blobs: dict[str, bytes] | None = None):
        self.blobs = blobs or {}
        self.calls = []

    def kv_get(self, key):
        return None

    def metric_values(self, name, since=None, tags=None, limit=1000):
        return []

    def metric_latest(self, name, tags=None):
        return None

    def checkpoint_jobs(self):
        self.calls.append("checkpoint_jobs")
        return list(self.blobs)

    def kv_get_bytes(self, key):
        self.calls.append(("get", key))
        return self.blobs.get(key.removeprefix("voynich/checkpoint/"))

    def kv_values_by_name(self, prefix):
        self.calls.append(("values", prefix))
        family = prefix.removeprefix("voynich/checkpoint/")
        return {job.removeprefix(family): blob for job, blob in self.blobs.items() if job.startswith(family)}


def rosetta(configs: int, finished: bool = True) -> dict:
    texts = [
        {"label": "manuscript ykeeschem", "configs": configs, "programs": 1 if configs else 0},
        {"label": "shuffled wheel 1 ykeeschem", "configs": 0, "programs": 0},
        {"label": "random target 1", "configs": 2, "programs": 1},
    ]
    return {"records": texts, "finished": finished, "done": {}}


def fake_view(api: FakeApi | None = None) -> StoreView:
    now = time.time()
    machines = {"vps": {"running": 2, "slots": 2, "available_mb": 2048, "time": now - 12, "nice": 19, "cores": 4}}
    counts = {"ceka": 3, "bezi": 2, "vysledky": 5, "dlq": 1, "topics": {"cpu": {"visible": 2, "in_flight": 1}, "test": {"visible": 0, "in_flight": 1}, "skipped": {"visible": 1, "in_flight": 0}}}
    return StoreView(
        api=api or FakeApi(),
        counts=counts,
        statuses={"f66r_k2_c23_1of625": {"host": "vps", "time": now, "text": ROSETTA_STATUS}, "sitostav_fp1_fs_0of8_ofr": {"host": "vps", "time": now, "text": FINGERPRINT_STATUS}},
        machines=machines,
        inflight={"f66r_k2_c23_1of625": {"host": "vps", "receipt": "r1"}, "sitostav_fp1_fs_0of8_ofr": {"host": "vps", "receipt": "r2"}},
        heartbeats={"f66r_k2_c23_1of625": now, "sitostav_fp1_fs_0of8_ofr": now},
        waiting=[
            {"content_str": "f66r_stateful: --ring 2 --shard 2 --shards 625", "topic": "cpu"},
            {"content_str": "f66r_stateful: --ring 2 --shard 3 --shards 625", "topic": "cpu"},
            {"content_str": "sito: --shard 4 --shards 600 --tag v2", "topic": "skipped"},
        ],
        in_flight=[{"receipt": "r1", "age_s": 600}, {"receipt": "r2", "age_s": 300}],
    )


@pytest.fixture
def data(tmp_path, monkeypatch):
    """data/checkpoints with one finished Rosetta shard and a finished sieve shard (a family nothing is queued for)."""
    folder = tmp_path / "data" / "checkpoints"
    (folder / "zpracovano").mkdir(parents=True)
    (folder / "f66r_k2_c23_0of625.json").write_text(json.dumps(rosetta(0)))
    (folder / "sito_0of600_ofr_c23_v2.json").write_text(json.dumps({"records": [{"program": "k1 · whole", "gain": 9}], "finished": True}))
    monkeypatch.setattr(lamac_prehled, "DATA", tmp_path / "data")
    monkeypatch.setattr(lamac_prehled, "CHECKPOINT_CACHE", tmp_path / "cache")
    monkeypatch.setattr(lamac_prehled, "KNOWN_MACHINES", ("vps", "t14"))
    lamac_prehled.pool_core_time.cache_clear()
    yield tmp_path
    lamac_prehled.pool_core_time.cache_clear()


def render(view: StoreView, summaries: Summaries, monkeypatch) -> str:
    monkeypatch.setattr(lamac_prehled, "store", lambda: view)
    return lamac_dashboard.render_page(view, summaries)


@pytest.fixture
def page(data, monkeypatch) -> str:
    return render(fake_view(), Summaries(data / "summaries.json"), monkeypatch)


def test_page_has_title_refresh_machines_and_no_script(page):
    assert "<title>Breakers: operations</title>" in page
    assert '<meta http-equiv="refresh" content="30">' in page
    assert "<td>vps</td>" in page and "2/2 of 4 cores<" in page and "2.0 GB" in page and re.search("1[23] s ago", page)
    assert "silent (no runner, or the machine is down)" in page
    assert "<script" not in page


def test_header_totals_and_warnings(page):
    header = page[: page.index("</header>")]
    assert "2/2 slots busy on 1 machines · waiting 3 · in flight 2 · results to collect 5 · DLQ 1" in header
    assert "DLQ 1: crashed jobs wait for a fix" in header and "without a record" not in header


def test_running_jobs_come_from_the_records_in_flight_and_their_statuses(page):
    running = page[page.index("<h2>Running</h2>") : page.index("<h2>Queue</h2>")]
    assert "f66r_k2_c23_1of625" in running and 'style="width:66.0%"' in running and "left 7 min" in running
    assert "sitostav_fp1_fs_0of8_ofr" in running and "5 %" in running and "left 1 h 08 min" in running


def test_queue_by_topic_and_family_parked_apart(page):
    queue = page[page.index("<h2>Queue</h2>") :]
    queue = queue[: queue.index("</section>")]
    assert "<td>cpu</td><td class=\"num\">2</td><td class=\"num\">1</td>" in queue
    assert "Rosetta: stateful wheel on f66r 2" in queue and "sieve of wheel programs (parked) 1" in queue


def test_active_families_only_with_progress_and_numbers(page):
    families = page[page.index("<h2>Active families</h2>") :]
    families = families[: families.index("</section>")]
    assert families.count('<div class="family">') == 2
    rosetta_block = families[: families.index("sieve with state")]
    assert "1 done · 1 in flight · 2 waiting · end ~" in rosetta_block
    assert "manuscript: 0 composing configs in 0 programs over 1 texts · nulls: 2 configs over 2 texts (1 with any)" in rosetta_block
    assert f'href="{lamac_dashboard.WRITEUPS}/stateful_wheel.html"' in rosetta_block
    assert "sieve of wheel programs" not in families


def test_finished_families_are_one_line_of_write_up_links(page):
    line = re.search(r'<p class="line">finished \(not read here\): (.*?)</p>', page).group(1)
    for family in lamac_dashboard.FAMILIES[2:]:
        assert f'<a href="../site/d/docs/rodiny/{family.writeup}.html">{family.title}</a>' in line
    assert "stateful_wheel" not in line and "sito_stavove" not in line
    assert line.endswith('<a href="../site/d/docs/rodiny/README.html">all families</a>')


def test_a_finished_family_is_never_read(data, monkeypatch):
    summaries = Summaries(data / "summaries.json")
    render(fake_view(), summaries, monkeypatch)
    assert summaries.parsed == 1
    assert not any("sito_" in key for key in summaries.used)


def test_second_run_parses_nothing_unchanged_and_a_changed_checkpoint_again(data, monkeypatch):
    first = Summaries(data / "summaries.json")
    render(fake_view(), first, monkeypatch)
    first.save()
    assert first.parsed == 1

    second = Summaries(data / "summaries.json")
    page = render(fake_view(), second, monkeypatch)
    second.save()
    assert second.parsed == 0 and "manuscript: 0 composing configs" in page

    (data / "data" / "checkpoints" / "f66r_k2_c23_0of625.json").write_text(json.dumps(rosetta(12)))
    third = Summaries(data / "summaries.json")
    page = render(fake_view(), third, monkeypatch)
    assert third.parsed == 1 and "manuscript: 12 composing configs in 1 programs" in page


def test_store_copies_of_an_active_family_come_in_one_request_and_only_when_due(data, monkeypatch):
    blobs = {f"f66r_k2_c23_{i}of625": gzip.compress(json.dumps(rosetta(i)).encode()) for i in range(5, 10)}
    blobs["sito_9of600_ofr_c23_v2"] = gzip.compress(b'{"finished": true, "records": []}')
    api = FakeApi(blobs)
    summaries = Summaries(data / "summaries.json")
    page = render(fake_view(api), summaries, monkeypatch)
    assert [c for c in api.calls if c != "checkpoint_jobs"] == [("values", "voynich/checkpoint/f66r_")]
    assert "6 done" in page and f"manuscript: {sum(range(5, 10))} composing configs" in page
    assert not (data / "cache" / "sito_9of600_ofr_c23_v2.json.gz").exists()

    api.calls.clear()
    render(fake_view(api), Summaries(data / "summaries.json"), monkeypatch)
    assert [c for c in api.calls if c != "checkpoint_jobs"] == []


def test_summary_ranks_by_gain_without_degenerate_failed_or_nan():
    state = {
        "finished": False,
        "records": [
            {"config": "a | static | word", "gain": 3.5},
            {"config": "b | static | word", "gain": 9.0, "out": "degenerate"},
            {"program": "c", "gain": 7, "null_failed": True},
            {"program": "d", "gain": float("nan")},
            {"program": "e", "gain": 5},
        ],
    }
    summary = lamac_dashboard.summarize(state)
    assert summary == {"finished": False, "records": 5, "top": [[5, "e"], [3.5, "a | static | word"]]}
    assert lamac_dashboard.family_numbers([summary]) == ["best by gain over the null: e (+5) · a | static | word (+3.5)"]


def test_fingerprint_shards_and_the_control_summarise_by_distance_with_gain_over_null():
    shard = {
        "finished": False,
        "records": [
            {"config": "k2 next whole | word+2 | word", "variants": {"none": {"distance": 1.5, "null_distance": 2.0, "gain": 0.5}}},
            {"config": "k4 twin sign | static | char", "variants": {"none": {"distance": 0.9, "null_distance": 0.8, "gain": -0.1}}},
            {"config": "k1 below half1 | word+1 | word", "variants": {"none": {"distance": 1.1, "null_distance": 1.3, "gain": 0.2}}},
            {"config": "k3 above sign | static | word", "out": "degenerate"},
        ],
    }
    control = {"finished": True, "records": [{"word+2": {"rank": 1, "of": 43, "records": {"word+2": {"distance": 0.4}, "static": {"distance": 0.9}, "char+1": {"distance": 0.7}}}}]}
    lines = lamac_dashboard.family_numbers([lamac_dashboard.summarize(shard), lamac_dashboard.summarize(control)])
    assert lines == [
        "control: planted word+2 ranks 1 of 43, lead +0.30 over the closest other rule",
        "fingerprints: 2 of 3 configs closer than their null; closest: k1 below half1 | word+1 | word d 1.10 (+0.20) · k2 next whole | word+2 | word d 1.50 (+0.50)",
    ]


def test_end_estimate_adds_the_waiting_rounds():
    running = [Row("a", left=10.0, elapsed=20.0), Row("b", left=20.0, elapsed=10.0)]
    assert lamac_dashboard.estimate_end(running, 3) == 15.0 + 2 * 30.0
    assert lamac_dashboard.estimate_end([Row("a")], 3) is None


def test_strings_are_escaped(data, monkeypatch):
    view = fake_view()
    view.inflight["teorie_<b>x</b>_ofr"] = {"host": "vps"}
    page = render(view, Summaries(data / "summaries.json"), monkeypatch)
    assert "<b>x</b>" not in page and "teorie_&lt;b&gt;x&lt;/b&gt;_ofr" in page


def test_store_down_is_the_header_and_nothing_else(data):
    page = lamac_dashboard.render_page(None, Summaries(data / "summaries.json"))
    assert lamac_dashboard.STORE_DOWN in page and "<h2>" not in page


def test_atomic_write(tmp_path):
    out = tmp_path / "dash.html"
    lamac_dashboard.write_atomically(out, "page")
    assert out.read_text(encoding="utf-8") == "page"
    assert [p.name for p in tmp_path.iterdir()] == ["dash.html"]


def honeycomb_machines() -> dict[str, dict]:
    now = time.time()
    return {
        "rpi5": {"running": 3, "slots": 3, "available_mb": 2048, "time": now, "cores": 4},
        "vps": {"running": 0, "slots": 2, "available_mb": 1024, "time": now, "state": "paused"},
    }


def honeycomb_rows() -> list[Row]:
    return [
        Row("teorie_o2_v1_line_ofr", host="rpi5", order=0, pct=100.0, left=1.0),
        Row("teorie_<b>y</b>_ofr", host="rpi5", order=0, pct=50.0),
        Row("slovo_ofr", host="rpi5", order=0, pct=0.0, left=40.0),
    ]


@pytest.fixture
def honeycomb() -> str:
    return lamac_dashboard.honeycomb_svg(["rpi5", "vps"], honeycomb_machines(), honeycomb_rows())


def hexes(svg: str) -> list[str]:
    return re.findall(r"<use [^>]*>.*?</use>", svg)


def test_honeycomb_has_one_hexagon_per_core(honeycomb):
    assert len(hexes(honeycomb)) == 6
    assert honeycomb.count('<path id="hx"') == 1


def test_honeycomb_colours_progress_green_to_yellow(honeycomb):
    by_title = {re.search("<title>(.*)</title>", h).group(1): h for h in hexes(honeycomb)}
    done = next(h for t, h in by_title.items() if "100 %" in t)
    fresh = next(h for t, h in by_title.items() if " 0 %" in t)
    fill = re.compile(r'fill="([^"]+)"')
    assert fill.search(done).group(1) == lamac_dashboard.progress_fill(100) != fill.search(fresh).group(1)
    assert f"--hex-start: {lamac_dashboard.progress_fill(0)};" in lamac_dashboard.CSS
    assert f"--hex-end: {lamac_dashboard.progress_fill(100)};" in lamac_dashboard.CSS


def test_honeycomb_idle_paused_and_titles(honeycomb):
    vps = [h for h in hexes(honeycomb) if "<title>vps:" in h]
    assert len(vps) == 2 and all('class="idle paused"' in h and "free slot" in h for h in vps)
    titles = re.findall("<title>(.*?)</title>", honeycomb)
    assert any("teorie_o2_v1_line_ofr" in t and "100 %" in t and "left 1 min" in t for t in titles)
    assert "<b>y</b>" not in honeycomb and "&lt;b&gt;y&lt;/b&gt;" in honeycomb


def test_honeycomb_order_is_stable():
    rows = honeycomb_rows()
    machines = honeycomb_machines()
    assert lamac_dashboard.honeycomb_svg(["rpi5"], machines, rows) == lamac_dashboard.honeycomb_svg(["rpi5"], machines, rows[::-1])


def test_silent_machine_is_one_dotted_hexagon_and_unused_cores_come_last():
    svg = lamac_dashboard.honeycomb_svg(["t14"], {}, [])
    assert len(hexes(svg)) == 1 and 'class="silent"' in svg
    beat = {"running": 2, "slots": 3, "cores": 4, "time": time.time()}
    jobs = [Row("teorie_o2_v1_line_ofr", host="vps", order=0, pct=10.0), Row("slovo_ofr", host="vps", order=0, pct=60.0)]
    cells = lamac_dashboard.core_cells("vps", beat, jobs)
    assert [classes for classes, _, _ in cells] == ["", "", "idle", "unused"]
    assert cells[-1] == ("unused", "", "vps: core left out of the pool")


def test_charts_stretch_to_the_section_width(honeycomb):
    hours = [3600.0 * i for i in range(24)]
    cores = lamac_dashboard.cores_chart_svg({"rpi5": [1.0] * 24}, hours, {"rpi5": 0})
    queue = lamac_dashboard.queue_chart_svg({"sito": [2.0] * 24}, [1.0] * 24, hours, {"sito": 0})
    tags = [re.match(r"<svg [^>]*>", svg).group(0) for svg in (cores, queue, honeycomb)]
    assert all("viewBox=" in tag and not re.search(r"\swidth=", tag) for tag in tags)
    assert "svg.chart { display: block; width: 100%;" in lamac_dashboard.CSS
