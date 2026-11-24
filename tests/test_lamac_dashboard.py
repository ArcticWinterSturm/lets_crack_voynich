import re
import gzip
import json
import time
import shlex
import pytest
import tomllib
import lamac_queue
from pool import lamac_view
from collections import Counter
from pool.lamac_view import Row
from pool import lamac_dashboard
from pool.lamac_view import StoreView
from pool.lamac_dashboard import FamilyRow
from pool.lamac_dashboard import Summaries

ROSETTA_STATUS = "f66r_k2_c23_1of625 @vps  f66r 17/26 words manuscript ykeischem  66%  0.00 tahů/s  zbývá 7 min  běží 10 min  17:00:00\n"
FINGERPRINT_STATUS = "sitostav_fp1_fs_0of8_ofr @rpi5  sitostav 1/3644 k4 twin below whole  5%  2.448 conf/s  left 68 min  running 4 min  17:16:42\n"


class FakeApi:
    """The store's reads the page makes, in memory; the store's checkpoints as gzipped blobs, every read counted."""

    def __init__(self, blobs: dict[str, bytes] | None = None):
        self.blobs = blobs or {}
        self.calls = []
        self.order_reads = 0

    def kv_get(self, key):
        return None

    def priority(self):
        return {"topics": ["urgent", "test", "cpu"], "pomalu": [], "skip": []}

    def call(self, method, path):
        self.calls.append(("call", path.split("?")[0]))
        return [{"content_str": json.dumps({"name": "kostra_p2_k2c23copy3wholernearest_g3_A"})}]

    def metric_values(self, name, since=None, tags=None, limit=1000):
        return []

    def metric_latest(self, name, tags=None):
        return None

    def checkpoint_jobs(self):
        self.calls.append("checkpoint_jobs")
        return list(self.blobs)

    def kv_values(self, prefix):
        self.order_reads += 1
        assert prefix == "voynich/command"
        return {
            "voynich/command/t14": {"command": "nice", "value": 15, "time": "2026-10-15T21:10:00"},
            "voynich/command_ack/vps": {"command": "pause", "time": "2026-10-15T21:03:41", "text": "ok"},
            "voynich/command_ack/t14": {"command": "deploy", "version": "20261015T185258Z-380215da", "time": "2026-10-15T20:53:00", "text": "ok"},
        }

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
    monkeypatch.setattr(lamac_view, "DATA", tmp_path / "data")
    monkeypatch.setattr(lamac_view, "CHECKPOINT_CACHE", tmp_path / "cache")
    monkeypatch.setattr(lamac_view, "KNOWN_MACHINES", ("vps", "t14"))
    lamac_view.pool_core_time.cache_clear()
    yield tmp_path
    lamac_view.pool_core_time.cache_clear()


def render(view: StoreView, summaries: Summaries, monkeypatch) -> str:
    monkeypatch.setattr(lamac_view, "store", lambda: view)
    return lamac_dashboard.render_page(view, summaries)


@pytest.fixture
def page(data, monkeypatch) -> str:
    return render(fake_view(), Summaries(data / "summaries.json"), monkeypatch)


def test_page_has_title_machines_and_only_the_page_script(page):
    assert "<title>Breakers: operations</title>" in page
    assert "http-equiv" not in page and page.rstrip().endswith("</html>")
    assert "<td>vps</td>" in page and "2/2 of 4 cores<" in page and "2.0 GB" in page and re.search("1[23] s ago", page)
    assert "silent (no runner, or the machine is down)" in page
    assert page.count("<script") == 1 and "<script>" + lamac_dashboard.PAGE_SCRIPT + "</script>" in page
    assert re.search(r'reloads every 30 s <span class="age" data-generated="\d{10}"></span>', page)


def test_header_totals_and_warnings(page):
    header = page[: page.index("</header>")]
    assert "2/2 slots busy on 1 machines · waiting 3 · in flight 2 · results to collect 5 · DLQ 1" in header
    assert "DLQ 1: crashed jobs wait for a fix" in header and "without a record" not in header


def test_running_jobs_come_from_the_records_in_flight_and_their_statuses(page):
    running = page[page.index("<h2>Running</h2>") :]
    running = running[: running.index("</section>")]
    assert "f66r_k2_c23_1of625" in running and 'style="width:66.0%"' in running and "left 7 min" in running
    assert "sitostav_fp1_fs_0of8_ofr" in running and "5 %" in running and "left 1 h 08 min" in running


def section(page: str, title: str) -> str:
    part = page[page.index(f"<h2>{title}</h2>") :]
    return part[: part.index("</section>")]


def views_of_vps(page: str) -> tuple[str, int, int, int]:
    """The vps row's jobs cell in the machines table, its honeycomb job cells, its Running rows, the total's busy."""
    machines = section(page, "Machines")
    cell = re.search(r"<td>vps</td><td>.*?</td><td class=\"num\">(.*?)</td>", machines).group(1)
    jobs = len(re.findall(r'<use [^>]*fill="hsl[^>]*><title>vps · ', machines))
    rows = len(re.findall(r'<td class="job">', section(page, "Running")))
    total = int(re.search(r'<tr class="total"><td>total</td><td></td><td class="num">(\d+)/', machines).group(1))
    return cell, jobs, rows, total


@pytest.mark.parametrize("reported", [3, 1])
def test_all_views_count_the_records_with_a_heartbeat_and_mark_the_machines_own_count(data, monkeypatch, reported):
    view = fake_view()
    view.machines["vps"] |= {"running": reported, "slots": 4}
    view.inflight["kostra_p2_stale"] = {"host": "vps", "receipt": "r3"}
    view.in_flight.append({"receipt": "orphan", "age_s": 900})
    page = render(view, Summaries(data / "summaries.json"), monkeypatch)

    cell, jobs, rows, total = views_of_vps(page)
    assert cell.startswith("2/4 of 4 cores") and f"≠{reported}</span>" in cell
    assert jobs == rows == total == 2
    assert "kostra_p2_stale" not in section(page, "Running")
    header = page[: page.index("</header>")]
    assert "2/4 slots busy" in header
    assert "in flight without record: 1" in header and "records without heartbeat: 1" in header


def test_no_mark_when_the_machine_agrees(page):
    cell, jobs, rows, total = views_of_vps(page)
    assert cell.startswith("2/2") and "≠" not in cell and jobs == rows == total == 2


def families_section(page: str) -> str:
    section = page[page.index("<h2>Families</h2>") :]
    return section[: section.index("</section>")]


def active_rows(page: str) -> list[str]:
    table = families_section(page).split('<details id="finished-families">')[0]
    return re.findall(r'<tr(?: class="numbered")?><td class="times">(?:(?!</tr>).)*?<td class="family"[^>]*>.*?</tr>', table)


FAMILY_SAMPLES = {
    "probe": ["probe_geo"],
    "hruba_plant_ind": ["hruba_plant_1of75_latin_shbench_open_s2_cap1_ind_k2", "hruba_plant_1of75_latin_shbench_open_s2_cap1_ind_km1_rev"],
    "hruba_plant_prevword": ["hruba_plant_1of75_latin_shbench_open_s2_cap1_prevword_k0"],
    "hruba_s3c_plant": ["hruba_plant_1of75_latin_shbench_open_s3c_cap1_ind_k0_s18_msh", "hruba_plant_1of75_latin_shbench_open_s3c_cap1_s18_msh_ins80_cov20to40"],
    "hruba_s3c_prevring_inrowring4sign": ["hruba_12of100_latin_shbench_open_s3c_cap1_prevring_k0_inrowring4sign_s18", "hruba_0of100_me_shbench_open_s3c_cap1_prevring_k0_rev_inrowring4sign_s18"],
    "hruba_s3c_prevring_inrowring4any": ["hruba_12of100_latin_shbench_open_s3c_cap1_prevring_k0_inrowring4any_s18", "hruba_0of100_me_shbench_open_s3c_cap1_prevring_k0_rev_inrowring4any_s18"],
    "hruba_s3c_prevring_inrowring3any": ["hruba_12of100_latin_shbench_open_s3c_cap1_prevring_k0_inrowring3any_s18", "hruba_0of100_me_shbench_open_s3c_cap1_prevring_k0_rev_inrowring3any_s18"],
    "hruba_s3c_prevring_inrowring1any": ["hruba_12of100_latin_shbench_open_s3c_cap1_prevring_k0_inrowring1any_s18", "hruba_0of100_me_shbench_open_s3c_cap1_prevring_k0_rev_inrowring1any_s18"],
    "hruba_s3c_prevring_inring4sign": ["hruba_12of100_latin_shbench_open_s3c_cap1_prevring_k0_inring4sign_s18", "hruba_0of100_me_shbench_open_s3c_cap1_prevring_k0_rev_inring4sign_s18"],
    "hruba_s3c_prevring_inrowhook311": ["hruba_12of100_latin_shbench_open_s3c_cap1_prevring_k0_inrowhook311_s18", "hruba_0of100_me_shbench_open_s3c_cap1_prevring_k0_rev_inrowhook311_s18"],
    "hruba_s3c_ind_k0": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k0_s18"],
    "hruba_s3c_ind_k0_rev": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k0_rev_s18"],
    "hruba_s3c_ind_k1": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k1_s18"],
    "hruba_s3c_ind_k1_rev": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k1_rev_s18"],
    "hruba_s3c_ind_km1": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_km1_s18"],
    "hruba_s3c_ind_km1_rev": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_km1_rev_s18"],
    "hruba_s3c_ind_k2": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k2_s18"],
    "hruba_s3c_ind_k2_rev": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k2_rev_s18"],
    "hruba_s3c_ind_km2": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_km2_s18"],
    "hruba_s3c_ind_km2_rev": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_km2_rev_s18"],
    "hruba_s3c_ind_k3": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k3_s18"],
    "hruba_s3c_ind_k3_rev": ["hruba_37of100_latin_shbench_open_s3c_cap1_ind_k3_rev_s18"],
    "hruba_s3c_page_cov20to40": ["hruba_42of500_latin_shbench_open_s3c_cap1_s18_cov20to40"],
    "hruba_s3c": ["hruba_37of100_latin_shbench_open_s3c_cap1_prevword_k0_nsh_s18", "hruba_1of100_latin_shbench_open_s3c_cap1_nsh_s18"],
    "hruba_s3_plant": ["hruba_plant_1of75_latin_shbench_open_s3b_cap1_prevword_k0_nsh_s18_msh"],
    "hruba_s3_prevword_k0": ["hruba_37of100_latin_shbench_open_s3b_cap1_prevword_k0_nsh_s18"],
    "hruba_s3_prevword_k0_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_prevword_k0_rev_nsh_s18"],
    "hruba_s3_prevword_k1": ["hruba_37of100_latin_shbench_open_s3b_cap1_prevword_k1_nsh_s18"],
    "hruba_s3_prevword_k1_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_prevword_k1_rev_nsh_s18"],
    "hruba_s3_prevword_km1": ["hruba_37of100_latin_shbench_open_s3b_cap1_prevword_km1_nsh_s18"],
    "hruba_s3_prevword_km1_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_prevword_km1_rev_nsh_s18"],
    "hruba_s3_broken": ["hruba_37of100_latin_shbench_open_s3_cap1_prevword_k0_nsh_s18", "hruba_plant_1of75_latin_shbench_open_s3_cap1_nsh_s18_msh"],
    "hruba_s3_page": ["hruba_42of100_latin_shbench_open_s3b_cap1_nsh_s18"],
    "hruba_s3_ind_k0": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k0_nsh_s18"],
    "hruba_s3_ind_k0_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k0_rev_nsh_s18"],
    "hruba_s3_ind_k1": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k1_nsh_s18"],
    "hruba_s3_ind_k1_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k1_rev_nsh_s18"],
    "hruba_s3_ind_km1": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_km1_nsh_s18"],
    "hruba_s3_ind_km1_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_km1_rev_nsh_s18"],
    "hruba_s3_ind_k2": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k2_nsh_s18"],
    "hruba_s3_ind_k2_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k2_rev_nsh_s18"],
    "hruba_s3_ind_km2": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_km2_nsh_s18"],
    "hruba_s3_ind_km2_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_km2_rev_nsh_s18"],
    "hruba_s3_ind_k3": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k3_nsh_s18"],
    "hruba_s3_ind_k3_rev": ["hruba_37of100_latin_shbench_open_s3b_cap1_ind_k3_rev_nsh_s18"],
    "hruba_s3_page_cov20to40": ["hruba_42of500_latin_shbench_open_s3b_cap1_nsh_s18_cov20to40"],
    "hruba_s3": ["hruba_1of75_latin_shbench_open_s3b_cap1", "hruba_1of75_latin_shbench_open_s3b_cap2_nsh_s18"],
    "hruba_plant": ["hruba_plant_1of75_latin_shbench_open_s2_cap1", "hruba_plant_1of75_latin_shbench_open_s2_cap2", "hruba_plant_1of75_latin_shbench_open_s2"],
    "hruba_ind_km2": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_km2"],
    "hruba_ind_km2_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_km2_rev"],
    "hruba_ind_km1": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_km1"],
    "hruba_ind_km1_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_km1_rev"],
    "hruba_ind_k0": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k0"],
    "hruba_ind_k0_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k0_rev"],
    "hruba_ind_k1": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k1"],
    "hruba_ind_k1_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k1_rev"],
    "hruba_ind_k2": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k2"],
    "hruba_ind_k2_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k2_rev"],
    "hruba_ind_k3": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k3"],
    "hruba_ind_k3_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_ind_k3_rev"],
    "hruba_ind": ["hruba_3of20_latin_shbench_open_s2_cap1_indword_k2", "hruba_3of20_latin_shbench_open_s2_cap1_ind_k5"],
    "hruba_prevword_km1": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_km1"],
    "hruba_prevword_km1_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_km1_rev"],
    "hruba_prevword_k0": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_k0"],
    "hruba_prevword_k0_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_k0_rev"],
    "hruba_prevword_k1": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_k1"],
    "hruba_prevword_k1_rev": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_k1_rev"],
    "hruba_prevword": ["hruba_3of20_latin_shbench_open_s2_cap1_prevword_k5"],
    "hruba_glyph": ["hruba_3of480_ofr_shglyph_s2_cap2"],
    "hruba_cap1": ["hruba_0of20_latin_shbench_open_s2_cap1", "hruba_11of20_oldczech_shbench_open_s2_cap1"],
    "hruba_cap2": ["hruba_0of20_latin_shbench_open_s2_cap2", "hruba_0of20_latin_shbench_open_s2"],
    "resplit_hruba": ["resplit_hruba_0of12_ofr", "resplit_hruba_0of8_italianmed"],
    "hruba_old": ["hruba_3of20_me_shbench_open", "hruba_0of12_ofr", "hruba_plant_1of75_latin_shbench_open"],
    "kostra_p1_check": ["kostra_p1_check", "kostra_p1_check_s8"],
    "kostra_p1_s8": ["kostra_p1_k4c34copy3first2_g2-4_B_s8"],
    "kostra_p1": ["kostra_p1_k4c23copy3first2_g2-4_B"],
    "kostra_p1null_s8": ["kostra_p1null_k2c34copy3first2rnexto4_g1_A_s8"],
    "kostra_p1null": ["kostra_p1null_k2c23copy3wholernearest_g2-4_B"],
    "kostra_p2e1": ["kostra_p2e1_k2c23copy3wholernearest_g3_A", "kostra_p2_e1_k2c23copy3wholernearest_g3_A"],
    "kostra_p2v2_close": ["kostra_p2v2_close_check", "kostra_p2v2_close_k2c23copy3wholernearesto4_g2-4_A_1of32"],
    "kostra_p2v2_weak": ["kostra_p2v2_weak_check", "kostra_p2v2_weak_k2c23copy3wholernearesto4_g2-4_B_2of31"],
    "kostra_p2v2_check": ["kostra_p2v2_check", "kostra_p2v2_check_s8", "kostra_p2v2_check_sb"],
    "kostra_p2v4_check": ["kostra_p2v4_check_s8"],
    "kostra_p2v4_s8_g24": ["kostra_p2v4_k2c23copy4wholernearest_g2-4_B_s8_3of15", "kostra_p2v4_k2c23signs4signrnearest_g2-4_A_s8"],
    "kostra_p2v3_check": ["kostra_p2v3_check_s8", "kostra_p2v3_check_s8_nul25"],
    "kostra_p2v3_s8_g24": ["kostra_p2v3_k2c23copy4wholernearest_g2-4_B_s8_nul25_3of4", "kostra_p2v3_k2c23signs4signrnearest_g2-4_A_s8_nul25", "kostra_p2v3_k4c34copy3proj_abovernearest_g2-4_B_s8"],
    "kostra_p2v2_s8_word": ["kostra_p2v2_k2c23copy3wholernearest_gword_B_s8_1of2", "kostra_p2v2_k2c23copy4wholernext_gword_B_s8_2of2"],
    "kostra_p2v2_s8_g24": ["kostra_p2v2_k4c34copy3proj_abovernearest_g2-4_B_s8", "kostra_p2v2_k2c23copy3wholernearest_g2-4_B_s8_2of2"],
    "kostra_p2v2_s8": ["kostra_p2v2_k2c23copy3wholernearest_g3_A_s8_1of2", "kostra_p2v2_k4c34copy3proj_abovernearest_g1_B_s8"],
    "kostra_p2v2_sb": ["kostra_p2v2_k2c34copy3first2rnearest_gword_B_sb"],
    "kostra_p2v2": ["kostra_p2v2_k2c23copy3wholernearest_g2-4_B", "kostra_p2v2_k4c23copy3proj_abovernearest_g2-4_B_17of336"],
    "kostra_p2_check": ["kostra_p2_check"],
    "kostra_p2_s8": ["kostra_p2_k2c34copy3proj_belowrnexto4_g1_A_s8"],
    "kostra_p2": ["kostra_p2_k2c23copy3wholernearest_g3_A"],
    "kostra_p3v2_sv": ["kostra_p3v2_check_nearest_sv", "kostra_p3v2_latin_k2c23copy3wholernearest_g2-4_B_sv"],
    "kostra_p3v4_check": ["kostra_p3v4_check_nearest_s8"],
    "kostra_p3v4_s8_g24": ["kostra_p3v4_latin_k2c23copy3wholernearest_g2-4_B_s8", "kostra_p3v4_italianmed_k2c23signs2signrnearest_g2-4_A_s8"],
    "kostra_p3v2_check": ["kostra_p3v2_check_nearest", "kostra_p3v2_check_nearest_s8"],
    "kostra_p3v2_s8_word": ["kostra_p3v2_latin_k2c23copy3wholernearest_gword_B_s8"],
    "kostra_p3v2_s8_g24": ["kostra_p3v2_latin_k2c23copy3wholernearest_g2-4_A_s8"],
    "kostra_p3v2_s8": ["kostra_p3v2_frm_k2c34signs4signrnearest_g1_A_s8"],
    "kostra_p3v2_sb": ["kostra_p3v2_frm_k2c34signs4signrnearest_g1_A_sb"],
    "kostra_p3v2": ["kostra_p3v2_ofr_k2c23copy3wholernearest_g2-4_B"],
    "kostra_p3": ["kostra_p3_check_nearest", "kostra_p3_frm_k2c34copy3proj_belowrnext_g1_A"],
    "kostra_p4v": ["kostra_p4v_check", "kostra_p4v_k2c34copy3proj_belowrnexto4_abbr_merged"],
    "kostra_p4s": ["kostra_p4s_check", "kostra_p4s_k4c34copy3proj_above_words"],
    "kostra_p4c": ["kostra_p4c_check", "kostra_p4c_k4c34copy3proj_below_merged_char_p2of3", "kostra_p4c_k2c23copy3first1_words_vword"],
    "kostra_p4": ["kostra_p4_check", "kostra_p4_k2c34signs4signrnearest"],
    "kostra_p5": ["kostra_p5_check", "kostra_p5_frm_k2c34copy3proj_belowrnexto4_g1_A"],
    "p2_repro": ["p2_repro"],
    "p3cov": ["p3cov_nearest", "p3cov_next"],
    "f66r": ["f66r_k2_c23_3of625", "f66r_k4_c23_0of90", "f66r"],
    "sitostav": ["sitostav_fp1_fs_0of8_ofr", "sitostav_fp1_fs_control_ofr", "sito_stateful"],
    "sito": ["sito_12of600_ofr_c23-12_v2", "sito_plant_0of300_latin_c23_m3"],
    "solver": ["solver_c23-34_ete_v1_3a_s6"],
    "old_teorie": ["old_teorie_o2_v1_page_latin", "old_teorie_o2_v1_pageline_s6_ofr_rukopis-null2_s2"],
    "teorie": ["teorie_o2_v13_pageline_s6_ofr_rukopis-null2_s2"],
    "jadro": ["jadro_letter_latin"],
    "seamc": ["seamc_A_qstrip_rskeep_oldczech_all", "seam_constraints"],
    "kolo": ["kolo_shift_step1_line_ofr", "prstenec13_pageline_ofr", "states64_me", "table_r3", "position_latin_nullclasspart_rukopis", "slovo_ofr", "jednotky_ofr", "page_frm"],
    "try": ["try_kostra-gate_20261019T115921_ec60c8", "try"],
    "solverkolo": ["solverkolo_B_standing_h2_0of6"],
    "solvermotion": ["solvermotion_M2_clean_h2_0", "solvermotion_M3_written_h3_2"],
    "ramstav_check": ["ramstav_check_cap1_latin_plant30", "ramstav_check_shift_row_latin_plant85", "ramstav_ctl_plant60_row_latin", "verify_plant50"],
    "ramstav": ["ramstav_cap1_latin", "ramstav_frame_oldczech", "ramstav_shift_ring3_pf49v-f66r_latin", "ramstav_ms_h23_row_latin", "ramstav_f85r1_d20"],
    "verdictg_check": ["verdictg_B_prevword_km1_latin_plantA", "verdictg_B_prevword_k0_rev_frm_plantk3"],
    "verdictg": ["verdictg_A_page_latin_03", "verdictg_B_prevword_k1_mhg_p0"],
    "verdict_check": ["verdict_A_page_latin_plantA", "verdict_B_prevword_k0_rev_oldczech_plantk3"],
    "verdict": ["verdict_A_prevword_k1_latin_07", "verdict_B_prevword_km1_mhg_p1"],
    "sieve_pool_cut": ["sieve_pool_l2_cut_0of17323", "sieve_pool_l2_cut_17322of17323"],
    "sieve_pool_compl": ["sieve_pool_l2_compl_5of143912"],
    "sieve_pool_l2x_cut": ["sieve_pool_l2x_cut_0of36040", "sieve_pool_l2x_cut_36039of36040"],
    "sieve_pool_l2x_compl": ["sieve_pool_l2x_compl_299401of299402"],
    "sieve_pool_l2xd_cut": ["sieve_pool_l2xd_cut_s300n3", "sieve_pool_l2xd_cut_c37_85_19", "sieve_pool_l2xd_cut_f0_4n100"],
    "sieve_pool_l2xd_compl": ["sieve_pool_l2xd_compl_s7n1", "sieve_pool_l2xd_compl_c37_85_134"],
    "sieve_pool_l2xd2_cut": ["sieve_pool_l2xd2_cut_s300n30", "sieve_pool_l2xd2_cut_c37_85_19n200", "sieve_pool_l2xd2_cut_f0_4n100"],
    "sieve_pool_l2xd2_compl": ["sieve_pool_l2xd2_compl_s7n4", "sieve_pool_l2xd2_compl_c37_85_134n20"],
    "sieve_pool_l2xd3_cut": ["sieve_pool_l2xd3_cut_s0n3", "sieve_pool_l2xd3_cut_c52_46_0n2", "sieve_pool_l2xd3_cut_f0_4n100"],
    "sieve_pool_l2xd4_cut": ["sieve_pool_l2xd4_cut_s0n3", "sieve_pool_l2xd4_cut_c52_46_0n2", "sieve_pool_l2xd4_cut_f0_4n100"],
    "sieve_pool_l2xd3des_cut": ["sieve_pool_l2xd3des_cut_s0n6", "sieve_pool_l2xd3des_cut_c0_46_0n4"],
    "sieve_pool_l2xd3merge_cut": ["sieve_pool_l2xd3merge_cut_s0n4", "sieve_pool_l2xd3merge_cut_c52_46_0n3"],
    "sieve_pool_l2xd3mergedes_cut": ["sieve_pool_l2xd3mergedes_cut_s0n4", "sieve_pool_l2xd3mergedes_cut_c52_46_0n3"],
    "sieve_pool_l2xd3drop_cut": ["sieve_pool_l2xd3drop_cut_s0n4", "sieve_pool_l2xd3drop_cut_c52_46_0n3"],
    "sieve_pool_l2xd3dropdes_cut": ["sieve_pool_l2xd3dropdes_cut_s0n4", "sieve_pool_l2xd3dropdes_cut_c52_46_0n3"],
    "sieve_pool_l2u3_cut": ["sieve_pool_l2u3_cut_s0n3", "sieve_pool_l2u3_cut_c4_4_0n15", "sieve_pool_l2u3_cut_f0_4n100"],
    "sieve_pool_l2u3merge_cut": ["sieve_pool_l2u3merge_cut_s0n4", "sieve_pool_l2u3merge_cut_c52_46_0n3"],
    "sieve_pool_l2xd2merge_cut": ["sieve_pool_l2xd2merge_cut_s0n22", "sieve_pool_l2xd2merge_cut_c52_46_0n17"],
    "sieve_pool_l2xd2drop_cut": ["sieve_pool_l2xd2drop_cut_s0n22", "sieve_pool_l2xd2drop_cut_c52_46_0n17"],
    "survread": ["survread_h2_0of47", "survread_h1_26of27"],
    "geo_readback": ["geo_readback_f66r_manuscript", "geo_readback_f66r_beside"],
    "geo_readback2": ["geo_readback2b_2a_plantA1_real_00", "geo_readback2b_2b_manuscript_signs7_01", "geo_readback2b_2a_power_07", "geo_readback2b_beside", "geo_readback2_2a_timm_wheel3_05", "geo_readback2b2_2aq_plantA1_wheel4_02", "geo_readback2b2_beside_q", "geo_readback2c_2aq_power_07", "geo_readback2c_2aq_timm3_wheel10_03", "geo_readback2c_beside_q", "geo_readback2d_2aq_power_qq_00", "geo_readback2d_2aq_power_qp_53"],
    "geo_readback2e": ["geo_readback2e_2aq_plantA1_real_00", "geo_readback2e_2aq_manuscript_signs7_01", "geo_readback2e_2aq_timm3_wheel10_03", "geo_readback2e_2aq_power_qq_00", "geo_readback2e_2aq_power_qp_58"],
    "geo_readback2f": ["geo_readback2f_2aq_plantA1_real_00", "geo_readback2f_2aq4_manuscript_signs7_01", "geo_readback2f_2aq_timm3_wheel10_03", "geo_readback2f_2aq4_power_qp_00"],
    "geo_readback3e": ["geo_readback3e_3aq_plantC1_real_00", "geo_readback3e_3aq4_manuscript_lines17_02", "geo_readback3e_3aq_power_qq_00"],
    "geo_readback3d": ["geo_readback3d_3aq_plantC1_real_00", "geo_readback3d_3aq_manuscript_lines17_02", "geo_readback3d_3aq_timm3_wheel10_03", "geo_readback3d_3aq_power_qq_00", "geo_readback3d_3aq_power_qp_52"],
    "geo_readback3": ["geo_readback3_3aq_plantC1_real_00", "geo_readback3_3aq_manuscript_lines17_02", "geo_readback3_3aq_power_41", "geo_readback3_3aq_timm3_wheel10_03", "geo_readback3b_3aq_plantC1_real_00", "geo_readback3b_3aq_power_63", "geo_readback3c_3aq_power_qq_00", "geo_readback3c_3aq_power_qp_63"],
    "label_readback": ["label_readback_1_plant_00", "label_readback_4_manuscript_13"],
    "wheel_vm_power": ["wheel_vm_power_A_01_0of4", "wheel_vm_power_C_20_7of8"],
    "f58r_blind": ["f58r_blind_w1_0000", "f58r_blind_w1_0211"],
    "short_programs": ["short_programs_w1_0000", "short_programs_w1_0004", "short_programs_w1any_0001"],
    "thread_envelope": ["thread_envelope_0000", "thread_envelope_0039"],
    "dial_sieve": ["dial_sieve_0000", "dial_sieve_0041"],
    "bench_sieve": ["bench_sieve_0000", "bench_sieve_0412"],
    "reader_sweep": ["reader_sweep_0000", "reader_sweep_0262"],
    "state_sweep": ["state_sweep_0000", "state_sweep_0630"],
    "state_more": ["state_more_0000", "state_more_1318"],
    "untwist_sweep": ["untwist_sweep_0000", "untwist_sweep_1200"],
    "untwist_tongues": ["untwist_tongues_0000", "untwist_tongues_1450"],
    "autokey_orders": ["autokey_orders_00000", "autokey_orders_04321"],
    "last_orders": ["last_orders_0000", "last_orders_0671"],
    "round_trip": ["round_trip_s12_0000", "round_trip_s12_0299", "round_trip_s3_0000"],
    "round_trip_prefix": ["round_trip_prefix_mark3_0000", "round_trip_prefix_marknear4_0117", "round_trip_prefix_thread11_0042", "round_trip_prefix_two1pair_0000", "round_trip_prefix_two13next_0042", "round_trip_prefix_two3pairone_0007"],
    "dial_sweep": ["dial_sweep_0000", "dial_sweep_0199", "dial_sweep_grow_0007", "dial_sweep_null3_0150", "dial_sweep_chain_0011"],
    "short_programs_w5abz": ["short_programs_w5abz_f58r_0000", "short_programs_w5abz_f66r_0017"],
    "short_programs_w4rotpara": ["short_programs_w4rotpara_1-2-34_0000", "short_programs_w4rotpara_12-3-4_0011", "short_programs_w4rotpara_1-23-4q_0002"],
    "short_programs_w4rotsum": ["short_programs_w4rotsum_12-3-4_0001"],
    "short_programs_w4rotany": ["short_programs_w4rotany_1-23-4_0002"],
    "short_programs_w4rotcut": ["short_programs_w4rotcut_1-2-34_unit_0000", "short_programs_w4rotcut_12-3-4_waround3_0004"],
    "short_programs_w4rotvis": ["short_programs_w4rotvis_1-23-4_0003"],
    "short_programs_w4rothid": ["short_programs_w4rothid_12-3-4_0000"],
    "short_programs_f66rcol": ["short_programs_f66rcol_w1_0000", "short_programs_f66rcol_w1cutany_waround3_0003", "short_programs_f66rcol_w1step_0021"],
    "short_programs_w3cutfirst": ["short_programs_w3cutfirst_before-sign_0000", "short_programs_w3cutfirst_wprev2-afterx_0003"],
    "short_programs_w3cutturns": ["short_programs_w3cutturns_after-wprev2_0001", "short_programs_w3cutturns_item-sign_0000"],
    "short_programs_w3eifix": ["short_programs_w3eifix_letter2_ip1_0000", "short_programs_w3eifix_word4_em1_0012"],
    "short_programs_w3eicut": ["short_programs_w3eicut_line3_opp_0003", "short_programs_w3eicut_letter4_ep1_0101"],
    "short_programs_w3eistep": ["short_programs_w3eistep_quarter_ip1_0000", "short_programs_w3eistep_word2_im1_0040"],
    "short_programs_w3eidrive": ["short_programs_w3eidrive_quarter_opp_0007"],
    "short_programs_w2": ["short_programs_w2fix_opp_0000", "short_programs_w2fix_ip1_0002"],
    "short_programs_w2walk": ["short_programs_w2step_im1_0011", "short_programs_w2drive_opp_0014"],
    "short_programs_w2cut": ["short_programs_w2cut_ip1_0019", "short_programs_w2cut_opp_0000"],
    "short_programs_w1walk": ["short_programs_w1para_0002", "short_programs_w1step_0027", "short_programs_w1drive_0000"],
    "short_programs_w1cut": ["short_programs_w1cut_unit_0000", "short_programs_w1cutany_waround3_0002", "short_programs_w1cut_wnext2_0004"],
    "short_programs_w1cutpara": ["short_programs_w1cutpara_before_0001", "short_programs_w1cutpara_unitafter_0000"],
    "survread_null": ["survread_null_h2_0of9", "survread_null_h3_0of1"],
    "survdl": ["survdl_h2_0of150", "survdl_h1_44of45"],
    "survdl_null": ["survdl_null_h2_0of9", "survdl_null_h3_0of1"],
    "sieve_pool": ["sieve_pool_l2_0of1000", "sieve_pool_l23_17of90000"],
}
SHADOWED_ON_PURPOSE = {
    "sieve_pool",
    "hruba_s3",
    "hruba_s3c",
    "hruba_plant",
    "hruba_ind",
    "hruba_prevword",
    "hruba_cap1",
    "hruba_cap2",
    "hruba_old",
    "kostra_p1",
    "kostra_p1null",
    "kostra_p2",
    "kostra_p2v2",
    "kostra_p3v2",
    "kostra_p1_s8",
    "kostra_p2_s8",
    "kostra_p2v2_s8",
    "kostra_p2v2_sb",
    "kostra_p3v2_s8",
    "kostra_p3v2_sb",
    "kostra_p3v2_check",
    "verdict",
    "verdictg",
}


def sample_names() -> list[tuple[str, str]]:
    return [(name, family) for family, names in FAMILY_SAMPLES.items() for name in names]


@pytest.mark.parametrize("name,family", sample_names())
def test_family_of_name_takes_the_first_pattern_of_the_registry(name, family):
    assert lamac_dashboard.family_of_name(name) == family


def test_every_family_of_the_registry_has_samples_and_the_samples_know_no_other():
    assert set(FAMILY_SAMPLES) == set(lamac_dashboard.load_registry())


def test_patterns_overlap_only_where_a_general_family_stands_behind_a_specific_one():
    registry = lamac_dashboard.load_registry()
    for name, family in sample_names():
        matching = [f.id for f in registry.values() if f.pattern.match(name)]
        assert matching[0] == family
        assert set(matching[1:]) <= SHADOWED_ON_PURPOSE, (name, matching)


def test_registry_ids_are_unique_the_fields_known_and_every_writeup_exists():
    entries = tomllib.loads(lamac_dashboard.REGISTRY.read_text(encoding="utf-8"))["family"]
    assert len({e["id"] for e in entries}) == len(entries) == len(lamac_dashboard.load_registry())
    for family in lamac_dashboard.load_registry().values():
        assert family.status in ("reads", "control", "old")
        assert not family.writeup or (lamac_dashboard.FAMILY_DOCS / f"{family.writeup}.md").exists(), family.id
        assert family.title


def test_every_title_is_short_enough_for_one_line_on_the_families_tab():
    long = {f.id: f.title for f in lamac_dashboard.load_registry().values() if len(f.title) > 40}
    assert not long


def test_registry_takes_a_description(tmp_path):
    path = tmp_path / "rodiny.toml"
    path.write_text('[[family]]\nid = "a"\npattern = "^a"\ntitle = "a"\ndescription = "the long a"\nstatus = "old"\n')
    assert lamac_dashboard.load_registry.__wrapped__(path)["a"].description == "the long a"


def test_registry_keeps_what_remotefox_said_apart_from_what_an_agent_added(tmp_path):
    path = tmp_path / "rodiny.toml"
    path.write_text('[[family]]\nid = "a"\npattern = "^a"\ntitle = "a"\nstatus = "old"\nremotefox = "the seam"\nagent = "row only"\n')
    family = lamac_dashboard.load_registry.__wrapped__(path)["a"]
    assert (family.remotefox, family.agent) == ("the seam", "row only")


def test_registry_with_an_unknown_field_a_repeated_id_or_a_bad_status_fails_loud(tmp_path):
    head = 'id = "a"\npattern = "^a"\ntitle = "a"\nstatus = "old"\n'
    for text, error in ((head + 'colour = "red"\n', "unknown fields"), (f"[[family]]\n{head}\n[[family]]\n{head}", "listed twice"), (head.replace("old", "maybe"), "status")):
        path = tmp_path / "rodiny.toml"
        path.write_text(text if text.startswith("[[") else "[[family]]\n" + text)
        with pytest.raises(ValueError, match=error):
            lamac_dashboard.load_registry.__wrapped__(path)


def test_titles_say_the_family_in_english():
    title = lamac_dashboard.family_title
    of = lamac_dashboard.family_of_name
    assert title(of("hruba_0of20_latin_shbench_open_s2_cap1")) == "hruba · cap1"
    assert title(of("hruba_0of20_latin_shbench_open_s2_cap2")) == "hruba · cap2"
    assert title(of("hruba_plant_1of75_latin_shbench_open_s2_cap1")) == "hruba · controls"
    assert title(of("hruba_plant_1of75_latin_shbench_open_s2_cap1_ind_k2")) == "hruba · controls · indicator"
    assert title(of("hruba_plant_1of75_latin_shbench_open_s2_cap1_prevword_k0")) == "hruba · controls · prev word"
    assert title(of("hruba_3of20_latin_shbench_open_s2_cap1_ind_k2")) == "hruba · indicator · step +2"
    assert title(of("hruba_3of20_latin_shbench_open_s2_cap1_ind_km1_rev")) == "hruba · indicator · step −1 · rev"
    assert title(of("hruba_3of20_latin_shbench_open_s2_cap1_prevword_k0")) == "hruba · prev word · step 0"
    assert title(of("hruba_3of20_latin_shbench_open_s2_cap1_prevword_km1_rev")) == "hruba · prev word · step −1 · rev"
    assert title(of("hruba_3of20_me_shbench_open")) == "hruba · old score"
    assert title(of("kostra_p2v2_k2c23copy3wholernearest_gword_B_s8_1of2")) == "kostra p2v2 · small grid · word"
    assert title(of("kostra_p2v2_k2c23copy3wholernearest_g2-4_B_s8_1of2")) == "kostra p2v2 · small grid · 2-4"
    assert title(of("kostra_p3v2_latin_k2c23copy3wholernearest_gword_B_s8")) == "kostra p3v2 · small grid · word"
    assert title(of("kostra_p2v2_check_s8")) == "kostra p2v2 · check"
    assert title(of("kostra_p2v2_k2c23copy3wholernearest_gword_B_sb")) == "kostra p2v2 · all configs (old)"
    assert title("f66r") == "Rosetta (f66r stateful)"


def test_the_description_is_the_hover_title_of_the_family_on_both_tables():
    tooltip = '<td class="family" title="brute force, last unit of the previous word sets the turn, step -1, row counted backwards">hruba · prev word · step −1 · rev</td>'
    active = FamilyRow("hruba_prevword_km1_rev", waiting=Counter(hruba=3), first=0)
    finished = FamilyRow("hruba_prevword_km1_rev", done={"a"})
    assert tooltip in lamac_dashboard.family_row(active, None, False)
    assert tooltip in lamac_dashboard.finished_families_html([finished])
    assert '<td class="family">kostra p2</td>' in lamac_dashboard.finished_families_html([FamilyRow("kostra_p2", done={"a"})])


def test_a_name_no_pattern_matches_is_an_unregistered_family_with_its_prefix():
    of = lamac_dashboard.family_of_name
    assert of("kostra_p9_k2c23copy3_g3_A") == "unregistered: kostra_p9"
    assert of("hruba2_3of20_latin") == "unregistered: hruba2"
    assert of("newprog_3of20_x") == "unregistered: newprog"
    assert lamac_dashboard.family_title("unregistered: kostra_p9") == "unregistered family: kostra_p9"


def test_the_page_warns_on_top_of_every_unregistered_family_with_its_job_count():
    rows = {"unregistered: kostra_p9": FamilyRow("unregistered: kostra_p9", waiting=Counter(cpu=3), done={"a", "b"}, dlq=1), "hruba_cap1": FamilyRow("hruba_cap1")}
    warning = lamac_dashboard.unregistered_html(rows)
    assert "unregistered family: kostra_p9: 6 jobs" in warning and "hruba" not in warning
    assert lamac_dashboard.unregistered_html({"hruba_cap1": FamilyRow("hruba_cap1")}) == ""


DIGITS_AS_ZERO = bytes.maketrans(b"123456789", b"000000000")
RESULTS_LOG_TAIL = 1_000_000


def line_shape(raw: bytes) -> bytes:
    """Every run of digits as one 0: the lines of one job file that differ only in shard, seed or count share a shape."""
    shaped = raw.translate(DIGITS_AS_ZERO)
    while b"00" in shaped:
        shaped = shaped.replace(b"00", b"0")
    return shaped


def job_file_names() -> list[tuple[str, str]]:
    """
    (file, job name) of the first and the last line of each line shape in data/*jobs*.txt, named as the queue names
    them (lamac_api.name_of): all 1.3 million lines (26 Oct 2026) through shlex take minutes, the shapes a few seconds.
    A variant told apart by one digit only (cap1 / cap2) in the middle of a shape is not looked at.
    """
    from pool.lamac_api import name_of

    names = []
    for path in sorted(lamac_view.DATA.glob("*jobs*.txt")):
        raw = path.read_bytes()
        lines, shapes = raw.split(b"\n"), line_shape(raw).split(b"\n")
        last = dict(zip(shapes, range(len(shapes))))
        first = dict(zip(reversed(shapes), reversed(range(len(shapes)))))
        for i in sorted(set(first.values()) | set(last.values())):
            line = lines[i].decode().strip()
            if line and not line.startswith("#"):
                names.append((path.name, name_of(line)))
    return names


def test_every_job_name_of_the_job_files_has_a_family():
    names = job_file_names()
    assert names
    unregistered = sorted({(file, name) for file, name in names if lamac_dashboard.family_of_name(name).startswith(lamac_dashboard.UNREGISTERED)})
    assert not unregistered, f"add a pattern to docs/distributed/rodiny/rodiny.toml: {unregistered[:20]}"


def test_every_job_name_of_the_latest_results_has_a_family():
    log = lamac_view.DATA / "results_log.jsonl"
    if not log.exists():
        pytest.skip("data/results_log.jsonl lives only where collect-results runs, not in git")
    start = max(0, log.stat().st_size - RESULTS_LOG_TAIL)
    with log.open("rb") as f:
        f.seek(start)
        records = f.read().split(b"\n")[1 if start else 0 :]
    names = {json.loads(raw)["name"] for raw in records if raw.strip()}
    assert names
    unregistered = sorted(name for name in names if lamac_dashboard.family_of_name(name).startswith(lamac_dashboard.UNREGISTERED))
    assert not unregistered, f"add a pattern to docs/distributed/rodiny/rodiny.toml: {unregistered[:20]}"


def test_writeup_links_follow_the_registry():
    assert "rodiny/hruba_sila.html" in lamac_dashboard.family_writeup("hruba_cap1")
    assert "rodiny/kostra.html" in lamac_dashboard.family_writeup("kostra_p2v2_s8_word")
    assert lamac_dashboard.family_writeup("try") == "" and lamac_dashboard.family_writeup("unregistered: x") == ""


def test_family_of_line_without_job_name_parsing():
    of = lamac_dashboard.family_of_line
    assert of("kostra_p2: --job kostra_p2_e1_k2c23copy3_g3_A --ring 2") == ("kostra_p2e1", "kostra_p2_e1_k2c23copy3_g3_A")
    assert of("f66r_stateful: --ring 2 --shard 392 --shards 625") == ("f66r", None)
    assert of("sito_stateful: --shard 1") == ("sitostav", None) and of("try: abc try_x any") == ("try", None)
    assert of("seam_constraints: --form B") == ("seamc", None)


def test_a_brute_force_line_gets_the_name_job_name_makes_of_its_options():
    plant = 'hruba: --plant "k3 prev whole + next next proj_above" --shard 1 --shards 75 --programs wheel_programs_list.jsonl --lang latin --sh bench --bench-order open --moves 20000 --tag shbench_open_s2_cap1'
    shard = "hruba: --shard 0 --shards 20 --programs wheel_programs_list.jsonl --lang oldczech --sh bench --bench-order open --moves 20000 --tag shbench_open_s2_cap2"
    old = "hruba: --programs wheel_programs_list.jsonl --shard 3 --shards 20 --lang me --check --tag shbench_open"
    for line in (plant, shard, old):
        assert lamac_dashboard.hruba_job_name(line) == lamac_queue.job_name(shlex.split(line))
    assert lamac_dashboard.family_of_line(plant) == ("hruba_plant", "hruba_plant_1of75_latin_shbench_open_s2_cap1")
    assert lamac_dashboard.family_of_line(shard)[0] == "hruba_cap2" and lamac_dashboard.family_of_line(old)[0] == "hruba_old"


def test_families_in_run_order_with_topics_hosts_and_progress(page):
    section = families_section(page)
    assert "topics in the order the runners ask them: test 0 (1 in flight) · cpu 2 (1 in flight) · skipped 1 · waiting in all 3" in section
    rows = active_rows(page)
    assert [re.search(r'family">(.*?)<', r).group(1) for r in rows] == ["sieve with state (fingerprints)", "Rosetta (f66r stateful)", "sieve"]
    rosetta = rows[1]
    assert "<tr><th></th><th>family</th><th>done / all</th><th>next</th><th>waiting</th><th>running now</th><th>last done</th><th>DLQ</th></tr>" in section
    assert re.findall(r'<td class="(\w+)"', rosetta) == ["times", "family", "progress", "num", "num", "hosts", "times", "num"]
    assert "2 cpu" in rosetta and ">next<" in rosetta and "vps 1" in rosetta and "1/625" in rosetta and "end ~" not in rosetta
    assert f'href="{lamac_dashboard.WRITEUPS}/stateful_wheel.html"' in rosetta
    assert "1 skipped (parked)" in rows[2] and ">parked<" in rows[2]
    numbers = (
        '<tr class="numbers"><td colspan="8"><details id="numbers-f66r"><summary>manuscript 0 configs</summary>'
        "<div>manuscript: 0 composing configs in 0 programs over 1 texts · nulls: 2 configs over 2 texts (1 with any)</div></details></td></tr>"
    )
    assert rosetta.startswith('<tr class="numbered">') and rosetta + numbers in section and section.count('<tr class="numbers">') == 1
    assert rows[0].startswith("<tr>") and rows[2].startswith("<tr>")


def test_numbers_row_reads_as_one_block_with_its_family():
    css = lamac_dashboard.CSS
    assert "tr.numbered td { border-bottom: 0; }" in css and "tr.numbered td, tr.numbers td { background: var(--bg); }" in css
    numbers_rule = re.search(r"^tr\.numbers td \{([^}]*)\}", css, re.MULTILINE).group(1)
    assert "border-bottom" not in numbers_rule and "padding: 0 8px 6px 2em" in numbers_rule and "font-size: .88em" in numbers_rule and "color: var(--muted)" in numbers_rule
    assert "tr.numbers details { margin-top: 0; }" in css and 'tr.numbers summary::after { content: " ▸"; }' in css and 'tr.numbers details[open] > summary::after { content: " ▾"; }' in css


def test_numbers_fold_per_family_and_keep_their_state_by_id_across_reloads(page):
    folds = re.findall(r'<details id="([^"]+)">', families_section(page))
    assert folds == ["numbers-f66r", "finished-families"]
    assert "<details id=\"numbers-f66r\" open" not in page
    script = lamac_dashboard.PAGE_SCRIPT
    assert 'fresh.querySelectorAll(\"details[id]\").forEach((d) => { const old = document.getElementById(d.id); if (old) d.open = old.open; });' in script
    assert 'document.querySelectorAll(\"details[id]\").forEach((d) => { try { const open = localStorage.getItem(`open:${d.id}`)' in script


def test_families_sort_by_label_running_then_next_then_after_n_then_the_rest():
    rows = [
        FamilyRow("finished", done={"a"}),
        FamilyRow("waits_later", waiting=Counter(cpu=2), first=7),
        FamilyRow("parked", waiting=Counter(skipped=1)),
        FamilyRow("waits_sooner", waiting=Counter(cpu=1), first=3),
        FamilyRow("runs_and_waits", running=Counter(vps=1), waiting=Counter(cpu=1), first=12),
        FamilyRow("runs", running=Counter(vps=1)),
    ]
    ranked = [r.key for r in sorted(rows, key=lamac_dashboard.family_rank)]
    assert ranked == ["runs", "waits_sooner", "waits_later", "runs_and_waits", "finished", "parked"]


def test_a_running_family_without_waiting_shows_above_one_that_is_next():
    rows = {
        "hruba_prevword": FamilyRow("hruba_prevword", running=Counter(rfoxstaging=13), waiting=Counter(hruba=76), first=0),
        "try": FamilyRow("try", running=Counter(rfoxstaging=1, rfoxplayground=1)),
    }
    ranked = sorted(rows.values(), key=lamac_dashboard.family_rank)
    labels = [re.findall(r'<td class="num">(.*?)</td>', lamac_dashboard.family_row(r, None, False))[0] for r in ranked]
    assert [r.key for r in ranked] == ["try", "hruba_prevword"] and labels == ["running", "next"]


def test_a_topic_beyond_the_peek_window_is_counted_and_said(data, monkeypatch):
    view = fake_view()
    view.counts["topics"]["cpu"]["visible"] = 7
    view.counts["ceka"] = 8
    page = render(view, Summaries(data / "summaries.json"), monkeypatch)
    section = families_section(page)
    assert "cpu: 5 waiting beyond the peek window, counted to Rosetta (f66r stateful)" in section
    assert "7 cpu" in active_rows(page)[1] and "(5 beyond the window)" in active_rows(page)[1]
    assert "add up to" not in section


def test_finished_families_stay_open_or_folded_across_reloads(page):
    assert '<details id="finished-families">' in families_section(page)
    script = lamac_dashboard.PAGE_SCRIPT
    assert "if (old) d.open = old.open" in script and "localStorage.setItem(`open:${e.target.id}`" in script and "localStorage.getItem(`open:${d.id}`)" in script
    assert script.count("try {") == 5 and script.count("catch {}") == 5


def test_dlq_and_finished_families_fold_below(page):
    folded = families_section(page).split('<details id="finished-families">')[1]
    assert "finished families (1)" in folded and "kostra p2" in folded and '<span class=warn>1</span>' in folded
    assert folded.count('<td class="family">') == 1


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


def test_store_copies_of_an_active_family_come_one_by_one_and_only_when_due(data, monkeypatch):
    blobs = {f"f66r_k2_c23_{i}of625": gzip.compress(json.dumps(rosetta(i)).encode()) for i in range(5, 10)}
    blobs["sito_9of600_ofr_c23_v2"] = gzip.compress(b'{"finished": true, "records": []}')
    api = FakeApi(blobs)
    summaries = Summaries(data / "summaries.json")
    page = render(fake_view(api), summaries, monkeypatch)
    assert [c for c in api.calls if c != "checkpoint_jobs" and c[0] != "call"] == [("get", f"voynich/checkpoint/f66r_k2_c23_{i}of625") for i in range(5, 10)]
    assert "6/625" in page and f"manuscript: {sum(range(5, 10))} composing configs" in page
    assert not (data / "cache" / "sito_9of600_ofr_c23_v2.json.gz").exists()

    api.calls.clear()
    render(fake_view(api), Summaries(data / "summaries.json"), monkeypatch)
    assert [c for c in api.calls if c != "checkpoint_jobs" and c[0] != "call"] == []


def test_summary_ranks_brute_force_by_vs_single_without_fixed_tables():
    state = {
        "finished": True,
        "records": [
            {"program": "k4 opposite proj_above", "turn_matters": False, "gain": 0.576, "vs_single": 0.30},
            {"program": "k2 opposite prev proj_above + prev prev proj_below", "turn_matters": True, "gain": 0.094, "vs_single": 0.191},
            {"program": "k3 prev whole", "turn_matters": True, "gain": 0.20, "vs_single": 0.05},
            {"program": "k1 below", "turn_matters": True, "cover": 0.1, "skipped": "málo kusů"},
        ],
    }
    summary = lamac_dashboard.summarize(state)
    assert summary["top"] == [[0.191, 0.094, "k2 opposite prev proj_above + prev prev proj_below"], [0.05, 0.2, "k3 prev whole"]] and "top_by_gain" not in summary
    assert lamac_dashboard.family_numbers([summary]) == (
        "best +0.191",
        ["best (vs no wheel): k2 opposite prev proj_above + prev prev proj_below +0.191 (null +0.094) · k3 prev whole +0.05 (null +0.2)"],
    )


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
    assert summary == {"finished": False, "records": 5, "top_by_gain": [[5, "e"], [3.5, "a | static | word"]]}
    assert lamac_dashboard.family_numbers([summary]) == ("best vs null +5", ["best (vs null): e (+5) · a | static | word (+3.5)"])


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
    headline, lines = lamac_dashboard.family_numbers([lamac_dashboard.summarize(shard), lamac_dashboard.summarize(control)])
    assert headline == "controls: worst rank 1"
    assert lines == [
        "control: planted word+2 ranks 1 of 43, lead +0.30 over the closest other rule",
        "fingerprints: 2 of 3 configs closer than their null; closest: k1 below half1 | word+1 | word d 1.10 (+0.20) · k2 next whole | word+2 | word d 1.50 (+0.50)",
    ]


def test_family_rate_is_the_drop_over_the_window(tmp_path):
    counts = tmp_path / "counts.json"
    now = 100_000.0
    stale = now - lamac_dashboard.RATE_WINDOW - 60
    start = now - 3600
    counts.write_text(json.dumps({"p2v2": [[stale, 500], [start, 100]], "sito": [[now - 60, 9]]}))
    rows = {
        "p2v2": FamilyRow("p2v2", running=Counter(vps=2), waiting=Counter(cpu=58, skipped=7)),
        "sito": FamilyRow("sito", waiting=Counter(cpu=9)),
        "done": FamilyRow("done"),
    }
    rates = lamac_dashboard.family_rates(counts, rows, now)
    assert rates == {"p2v2": 40 / 3600}
    assert json.loads(counts.read_text()) == {"p2v2": [[start, 100], [now, 60]], "sito": [[now - 60, 9], [now, 9]]}


def test_end_time_has_the_date_only_off_today():
    assert re.fullmatch(r"\d\d:\d\d", lamac_dashboard.end_time(time.time()))
    assert re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", lamac_dashboard.end_time(time.time() + 2 * 86400))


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


def result(name: str, host: str, when: str) -> str:
    return json.dumps({"receipt": f"{name}{host}{when}", "name": name, "line": "x", "host": host, "time": when, "status": "", "collected": when}) + "\n"


NOON = time.mktime(time.strptime("2026-10-17T12:00:00", "%Y-%m-%dT%H:%M:%S"))


def test_done_per_machine_counts_each_job_and_host_once(data):
    (data / "data" / "results_log.jsonl").write_text(
        result("a", "vps", "2026-10-17T10:00:00")
        + result("a", "vps", "2026-10-17T11:00:00")
        + result("b", "vps", "2026-10-15T10:00:00")
        + result("a", "t14", "2026-10-16T13:00:00")
        + result("c", "bherzet", "2026-10-14T10:00:00")
        + json.dumps({"receipt": "n", "name": "d", "note": "stale result, acked without data"})
        + "\n"
    )
    done = lamac_view.done_by_host(NOON)
    assert done.total == {"vps": 2, "t14": 1, "bherzet": 1} and done.recent == {"vps": 1, "t14": 1} and done.jobs == 3


def test_done_reads_only_the_appended_lines_and_a_rewritten_log_again(data):
    log = data / "data" / "results_log.jsonl"
    log.write_text(result("a", "vps", "2026-10-17T10:00:00") + result("b", "vps", "2026-10-17T10:00:00"))
    assert lamac_view.done_by_host(NOON).total == {"vps": 2}

    log.write_text(log.read_text().replace('"name": "b"', '"name": "x"'))
    with log.open("a") as f:
        f.write(result("c", "t14", "2026-10-17T11:30:00") + '{"receipt": "half')
    assert lamac_view.done_by_host(NOON).total == {"vps": 2, "t14": 1}
    with log.open("a") as f:
        f.write('", "name": "d", "host": "t14", "time": "2026-10-17T11:40:00"}\n')
    done = lamac_view.done_by_host(NOON)
    assert done.total == {"vps": 2, "t14": 2} and done.jobs == 4

    log.write_text(result("z", "rpi5", "2026-10-17T10:00:00"))
    assert lamac_view.done_by_host(NOON).total == {"rpi5": 1}


def test_machines_table_shows_done_per_machine_the_ones_out_of_the_pool_and_the_total(data, monkeypatch):
    when = time.strftime("%Y-%m-%dT%H:%M:%S")
    (data / "data" / "results_log.jsonl").write_text(
        result("a", "vps", when) + result("a", "vps", when) + result("b", "vps", "2026-01-01T00:00:00") + result("a", "bherzet", when)
    )
    machines = section(render(fake_view(), Summaries(data / "summaries.json"), monkeypatch), "Machines")
    assert "<th>done 24&nbsp;h</th><th>done in&nbsp;all</th>" in machines
    assert re.search(r'<td>vps</td>.*?s ago</td><td class="num">1</td><td class="num">2</td></tr>', machines)
    assert '<tr class="silent"><td>bherzet</td><td colspan="5">not in the pool</td><td class="num">1</td><td class="num">1</td></tr>' in machines
    assert re.search(r'<td>t14</td><td colspan="5">silent[^<]*</td><td class="num">0</td><td class="num">0</td>', machines)
    assert "2 distinct jobs done (1 finished on two machines too)" in machines
    assert re.search(r'<tr class="total">.*<td class="num">2</td><td class="num">3</td></tr>', machines)


def test_a_retired_machine_is_out_of_service_not_silent_and_leaves_the_flow(data, monkeypatch):
    monkeypatch.setattr(lamac_view, "KNOWN_MACHINES", ("vps", "t14", "rpi5"))
    monkeypatch.setattr(lamac_view, "RETIRED_MACHINES", {"rpi5": "out of service since 21 Oct 2026"})
    (data / "data" / "results_log.jsonl").write_text(result("a", "rpi5", "2026-01-01T00:00:00"))
    page = render(fake_view(), Summaries(data / "summaries.json"), monkeypatch)
    machines = section(page, "Machines")
    assert '<tr class="silent"><td>rpi5</td><td colspan="5">out of service since 21 Oct 2026</td>' in machines
    assert not re.search(r"<td>rpi5</td><td colspan=\"5\">silent", machines)
    flow = section(page, "How it flows")
    assert "controller (rfoxstaging)" in flow and ">rpi5<" not in flow


def test_running_is_one_table_with_a_heading_row_per_machine(page):
    running = section(page, "Running")
    assert running.count("<table") == 1 and '<tr class="host"><th colspan="5">vps' in running


def test_machines_name_their_code_mark_one_off_the_latest_and_say_the_latest(data, monkeypatch):
    view = fake_view()
    view.machines["vps"] |= {"version": "20261016T090000Z-0a1b2c3d", "release": "v36"}
    view.machines["t14"] = {"running": 0, "slots": 3, "available_mb": 4096, "time": time.time(), "version": "20261017T131019Z-19d42905", "release": "v37"}
    view.latest = {"version": "20261017T131019Z-19d42905", "seq": 37}
    machines = section(render(view, Summaries(data / "summaries.json"), monkeypatch), "Machines")
    assert machines.startswith('<h2>Machines</h2><p class="summary">latest <span title="20261017T131019Z-19d42905">v37</span></p>')
    assert '<td>vps&nbsp;<span class="release behind" title="20261016T090000Z-0a1b2c3d; not the latest v37">(v36)</span></td>' in machines
    assert '<td>t14&nbsp;<span class="release" title="20261017T131019Z-19d42905">(v37)</span></td>' in machines


def test_no_code_marks_without_a_deploy_or_versions(page):
    machines = section(page, "Machines")
    assert "latest" not in machines and "release" not in machines


def test_a_machine_without_a_release_names_its_git_revision_and_is_marked_off_the_latest(data, monkeypatch):
    view = fake_view()
    view.machines["vps"] |= {"version": "9dccdc65+dirty", "release": None}
    view.machines["t14"] = {"running": 0, "slots": 3, "available_mb": 4096, "time": time.time(), "version": "unknown", "release": None}
    view.latest = {"version": "20261017T150000Z-9dccdc65", "seq": 1}
    machines = section(render(view, Summaries(data / "summaries.json"), monkeypatch), "Machines")
    assert '<td>vps&nbsp;<span class="release behind" title="9dccdc65+dirty; not the latest v1">(9dccdc65+dirty)</span></td>' in machines
    assert '<td>t14&nbsp;<span class="release behind" title="unknown; not the latest v1">(?)</span></td>' in machines


def flow_of(page: str) -> str:
    return re.search(r'<svg class="flow".*?</svg>(?=</div></section>)', page, re.DOTALL).group(0)


def test_flow_sits_inside_main_between_the_header_and_the_machines(page):
    main = page[page.index("<main>") : page.index("</main>")]
    assert main.index("</header>") < main.index("<h2>How it flows</h2>") < main.index("<h2>Machines</h2>")


def test_flow_has_one_box_per_machine_in_table_order(page):
    svg = flow_of(page)
    boxes = re.findall(r'<g class="machine (\w+)"[^>]*><title>([^<]*)</title>', svg)
    assert [title.split(":")[0] for _, title in boxes] == ["vps", "t14"]
    assert [state for state, _ in boxes] == ["running", "silent"]
    vps = svg[svg.index('<g class="machine running"') :]
    vps = vps[: vps.index("</g></g>")]
    assert ">running 2/2</text>" in vps and len(re.findall(r'<use href="#fl-hx"', vps)) == 4 and vps.count('fill="hsl(') == 2
    assert "2/2 slots of 4 cores · 2.0 GB free" in vps


def test_flow_prints_the_header_totals_and_the_orders(page):
    svg = flow_of(page)
    for text in ("waiting 3", "cpu 2 · skipped 1", "in flight 2 · to collect 5", "crashed (DLQ) 1", "1 order pending", "last pause", "→ vps 21:03"):
        assert f">{text}</text>" in svg
    assert re.search(r">refreshed \d\d:\d\d:\d\d</text>", svg) and "Machines: 2 of 2 slots busy on 1 machines" in svg


def test_flow_reads_the_orders_in_one_request(data, monkeypatch):
    api = FakeApi()
    render(fake_view(api), Summaries(data / "summaries.json"), monkeypatch)
    assert api.order_reads == 1


def test_flow_long_order_argument_is_cut():
    lines = lamac_dashboard.last_order_lines(({}, {"vps": {"command": "deploy", "version": "20261015T185258Z-380215da", "time": "2026-10-15T20:53:00"}}))
    assert lines == ["last deploy 20261015T185258…", "→ vps 20:53"]
    assert lamac_dashboard.last_order_lines(None) == ["add · deploy · pause", "nice · slots · drain"]


def test_flow_icons_are_embedded_once_and_nothing_points_out(page):
    svg = flow_of(page)
    symbols = re.findall(r'<symbol id="([^"]+)"', svg)
    assert len(symbols) == len(set(symbols)) == len(lamac_dashboard.FLOW_ICONS)
    assert svg.count("data:image/svg+xml;base64,") == len(lamac_dashboard.FLOW_ICONS)
    hrefs = re.findall(r'href="([^"]*)"', svg)
    assert hrefs and all(h.startswith(("#", "data:image/svg+xml;base64,")) for h in hrefs)
    ids = re.findall(r' id="([^"]+)"', page)
    assert len(ids) == len(set(ids))


def test_flow_last_round_sums_the_runners_points():
    ticks = [(1000.0, 7.0), (1003.0, 6.0), (1600.0, 3.0), (1605.0, 14.0), (1620.0, 8.0)]
    assert lamac_dashboard.last_round(ticks) == (1620.0, 25.0)


def test_flow_wraps_many_machines_and_shrinks_a_wide_honeycomb(data, monkeypatch):
    view = fake_view()
    hosts = [f"m{i}" for i in range(18)]
    view.machines = {host: {"running": 0, "slots": 144, "cores": 144, "available_mb": 1024, "time": time.time()} for host in hosts}
    svg, _ = lamac_dashboard.flow_machines(view, hosts, [])
    offsets = re.findall(r'transform="translate\(([\d.]+),(\d+)\)"><title>', svg)
    assert len({y for _, y in offsets}) == 2 and max(float(x) for x, _ in offsets) < lamac_dashboard.FLOW_WIDTH - 100
    scales = [float(s) for s in re.findall(r"scale\(([\d.]+)\)", svg)]
    assert scales and all(s < 1 for s in scales)
