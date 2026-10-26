import gzip
import json
import pytest
import lamac_api
import threading
import lamac_view
import lamac_hruba_rank as rank
from pathlib import Path
from lamac_view import Row


STATUS = (
    "jadro_letter_ofr @rpi5  kontrola 3/8 nula 0  27%  849 tahů/s  zbývá 21 min  běží 30 min  16:49:33\n"
    "bity  dno 3.02 ├───────●○───────────────────┤ 5.41 náhodný klíč    teď 3.72  nejlepší 3.68  cíl ≤ 3.27\n"
    "hotové fáze: stavy 3.30\n"
)


def test_read_progress_takes_phase_times_and_gauge():
    row = Row("jadro_letter_ofr")
    lamac_view.read_progress(row, STATUS)
    assert (row.phase_k, row.phase_n, row.phase_text) == (3, 8, "kontrola 3/8 · nula 0")
    assert (row.pct, row.speed, row.left, row.elapsed, row.stamp) == (27.0, 849.0, 21.0, 30.0, "16:49")
    assert (row.floor, row.start_bits, row.now, row.best, row.goal) == (3.02, 5.41, 3.72, 3.68, 3.27)


def test_read_progress_unknown_time_left():
    row = Row("x")
    lamac_view.read_progress(row, "x @rpi5  kontrola 1/8 jeden klíč  0%  0 tahů/s  zbývá ?  běží 0 min  16:49:33\n")
    assert row.left is None and row.phase_k == 1


def test_read_progress_takes_the_english_status_of_the_brute_force():
    row = Row("try_lamac-hruba_x")
    lamac_view.read_progress(row, "try_lamac-hruba_x @vps  hruba 12/1119 k2 · whole  1%  0.05 programs/s  left 362 min  running 4 min  15:02:11\nprograms done 11, annealed 2, skipped (cover, written, table, unmeasurable) 9\nmeaning: nothing to judge yet\n")
    assert (row.phase_k, row.phase_n, row.pct, row.speed, row.left, row.elapsed) == (12, 1119, 1.0, 0.05, 362.0, 4.0)
    assert row.sieve_meaning == "nothing to judge yet"


def test_read_progress_takes_the_head_of_geo_readback_without_a_rate():
    """Verbatim from the store, 26 Oct 2026: geo_readback.Progress (and label_readback through it) writes `… left`."""
    row = Row("geo_readback_f66r_manuscript_00")
    lamac_view.read_progress(row, "geo_readback_f66r_manuscript_00 @rfoxstaging  part 257/432 manuscript signs:1  59%  … left 4 min  running 6 min  16:44:03\n")
    assert (row.phase_k, row.phase_n, row.phase_text, row.pct, row.speed, row.left, row.elapsed, row.stamp) == (257, 432, "part 257/432 · manuscript signs:1", 59.0, None, 4.0, 6.0, "16:44")
    row = Row("label_readback_1_plant_03")
    lamac_view.read_progress(row, "label_readback_1_plant_03 @forpsi  part 432/432 done  100%  … left 0 min  running 13 min  16:44:08\n")
    assert (row.phase_k, row.pct, row.left, row.elapsed) == (432, 100.0, 0.0, 13.0)


def test_read_progress_takes_a_head_with_no_rate_at_all():
    row = Row("survread_h1_0of4")
    lamac_view.read_progress(row, "survread_h1_0of4 @vps  survivors 3/40 k2 below whole  8%  left 31 min  running 2 min  09:10:11\n")
    assert (row.phase_k, row.phase_n, row.speed, row.left) == (3, 40, None, 31.0)


def test_read_progress_takes_any_one_word_unit_of_the_rate():
    row = Row("x")
    lamac_view.read_progress(row, "x @vps  pages 2/9 f1r  22%  1,204.50 pages/s  left ?  running 0 min  09:10:11\n")
    assert (row.speed, row.left) == (1204.5, None)


def test_bar():
    assert lamac_view.bar(0, 4) == "░░░░"
    assert lamac_view.bar(50, 4) == "██░░"
    assert lamac_view.bar(100, 4) == "████"


def test_balls():
    assert lamac_view.balls(0) == "○○○○" and lamac_view.balls(4) == "●●●●" and lamac_view.balls(2) == "●●○○" and lamac_view.balls(None) == "····"


def test_rank_histogram_and_verdicts():
    assert rank.histogram([-1.3, -1.2, -0.4, 0.0]).startswith("−1 │█")
    assert rank.verdict({"gain": 0.5, "vs_single": 0.35}) == "velmi dobrý"
    assert rank.verdict({"gain": 0.5, "vs_single": -0.5}) == "špatný"
    assert rank.overall_verdict([], []) == "zatím nic prožíháno"
    bad = [{"gain": 0.3, "vs_single": -0.5}]
    assert rank.overall_verdict(bad, []).startswith("žádná naděje")
    good = [{"gain": 0.5, "vs_single": 0.4}]
    assert rank.overall_verdict(good, good).startswith("JE CO ČÍST")
    weak = [{"gain": 0.1, "vs_single": 0.05}]
    assert rank.overall_verdict(weak, weak).startswith("slabé")


def test_only_breaker_families_are_jobs():
    assert lamac_view.is_job_name("teorie_o2_v13_page_s6_ofr") and lamac_view.is_job_name("hruba_0of4_latin") and lamac_view.is_job_name("states64_ofr_kontrola")
    assert not lamac_view.is_job_name("c") and not lamac_view.is_job_name("smoke_x")


def test_program_words():
    assert lamac_view.program_words("k4 opposite opposite sign") == "písmeno najdi na kruhu 4 → naproti → naproti → opiš značku"
    assert lamac_view.program_words("k2 below half1 + twin next whole") == "písmeno najdi na kruhu 2 → dovnitř → opiš první půlku a k tomu přidej: od téhož písmene → na stejný text jiného kruhu → o položku dál → opiš celou položku"


def test_occupancy_runs_only_records_with_a_heartbeat_and_counts_the_rest_apart():
    inflight = {"a": {"host": "vps", "receipt": "r1"}, "b": {"host": "vps", "receipt": "r2"}, "c": {"host": "t14", "receipt": "r3"}}
    in_flight = [{"receipt": r, "age_s": 900} for r in ("r1", "r2", "r3", "lost")] + [{"receipt": "young", "age_s": 10}]
    view = lamac_view.StoreView(None, {}, {}, {"vps": {"running": 3, "slots": 4}}, inflight, {"a": 1.0, "b": 1.0}, [], in_flight)
    occ = view.occupancy
    assert occ.jobs == {"a": "vps", "b": "vps"} and occ.on("vps") == 2 and occ.on("t14") == 0
    assert occ.stale == ["c"] and occ.orphans == 1
    assert view.occupancy is occ
    assert lamac_view.pool_cores(view.machines, occ) == (2, 4, 1)


def test_rank_shard_state_and_host_come_from_the_store_statuses():
    import time
    fresh = {"time": time.time() - 60, "text": "hruba_0of4_latin @rpi5  hruba 1/2 x  0%"}
    old = {"time": time.time() - 3600, "text": "hruba_1of4_latin @rfoxstaging  hruba 1/2 x  0%"}
    assert rank.shard_state({"finished": True}, None) == "hotovo"
    assert rank.shard_state({}, fresh) == "běží"
    assert rank.shard_state({}, old) == "stojí"
    assert rank.shard_state({}, None) == "stojí"
    assert rank.shard_host(fresh) == "rpi5"
    assert rank.shard_host(None) == ""


class FakeApi:
    """The store and the results queue in memory; every call that settles or deletes is recorded."""

    def __init__(self, checkpoints: dict[str, dict], results: list[tuple[str, dict]] = (), aside: Path | None = None):
        self.store = {name: json.dumps(state).encode() for name, state in checkpoints.items()}
        self.messages = list(results)
        self.aside = aside
        self.acked = []
        self.forgotten = []

    def results(self) -> list[tuple[str, dict]]:
        return list(self.messages)

    def fetch_checkpoint(self, job: str) -> bytes | None:
        return self.store.get(job)

    def results_done(self, receipts: list[str]) -> None:
        self.acked.extend(receipts)

    def forget_jobs(self, jobs: list[str]) -> None:
        for job in jobs:
            assert (self.aside / f"{job}.json").exists(), "deleted from the store before the copy was put aside"
            self.forgotten.append(job)
            self.store.pop(job, None)


def message(name: str) -> dict:
    return {"name": name, "line": f"sito: {name}", "host": "t14", "time": "2026-10-15T10:00:00", "status": "done"}


def test_collect_results_copies_before_acking_and_keeps_unfinished_in_the_queue(tmp_path):
    folder = tmp_path / "checkpoints"
    folder.mkdir()
    (folder / "sito_2of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1, 2, 3, 4]}))
    api = FakeApi(
        {"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2, 3]}, "sito_1of4_ofr_c23": {"records": [1]}, "sito_2of4_ofr_c23": {"finished": True, "records": [1, 2]}},
        [("r0", message("sito_0of4_ofr_c23")), ("r1", message("sito_1of4_ofr_c23")), ("r2", message("sito_2of4_ofr_c23")), ("r3", message("sito_3of4_ofr_c23"))],
    )
    verdicts = lamac_api.collect_results(api, folder)
    assert verdicts == {
        "sito_0of4_ofr_c23": "saved 3 records, acked",
        "sito_1of4_ofr_c23": "NOT acked: the store's checkpoint is not finished",
        "sito_2of4_ofr_c23": "already here, acked",
        "sito_3of4_ofr_c23": "NOT acked: no checkpoint in the store and none here",
    }
    assert api.acked == ["r0", "r2"]
    assert json.loads((folder / "sito_0of4_ofr_c23.json").read_text())["records"] == [1, 2, 3]
    assert len(json.loads((folder / "sito_2of4_ofr_c23.json").read_text())["records"]) == 4
    logged = [json.loads(line) for line in (tmp_path / "results_log.jsonl").read_text().splitlines()]
    assert [(e["receipt"], e["name"], e["host"]) for e in logged] == [("r0", "sito_0of4_ofr_c23", "t14"), ("r2", "sito_2of4_ofr_c23", "t14")]
    assert not list(folder.glob("*.tmp"))


def test_collect_results_takes_a_bigger_finished_copy_and_one_already_put_aside(tmp_path):
    folder = tmp_path / "checkpoints"
    (folder / "zpracovano").mkdir(parents=True)
    (folder / "sito_0of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1]}))
    (folder / "zpracovano" / "sito_1of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1]}))
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2]}}, [("r0", message("sito_0of4_ofr_c23")), ("r1", message("sito_1of4_ofr_c23"))])
    assert lamac_api.collect_results(api, folder) == {"sito_0of4_ofr_c23": "saved 2 records, acked", "sito_1of4_ofr_c23": "already here, acked"}
    assert api.acked == ["r0", "r1"]


def test_collect_results_saves_a_new_run_over_an_equal_put_aside_copy_but_never_a_shorter_one(tmp_path):
    folder = tmp_path / "checkpoints"
    (folder / "zpracovano").mkdir(parents=True)
    (folder / "zpracovano" / "sito_0of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1, 2]}))
    (folder / "sito_1of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1, 2, 3]}))
    api = FakeApi(
        {"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2], "mark_only": "M11"}, "sito_1of4_ofr_c23": {"finished": True, "records": [1, 2]}},
        [("r0", message("sito_0of4_ofr_c23")), ("r1", message("sito_1of4_ofr_c23"))],
    )
    assert lamac_api.collect_results(api, folder) == {"sito_0of4_ofr_c23": "saved 2 records, acked", "sito_1of4_ofr_c23": "already here, acked"}
    assert json.loads((folder / "sito_0of4_ofr_c23.json").read_text())["mark_only"] == "M11"
    assert len(json.loads((folder / "sito_1of4_ofr_c23.json").read_text())["records"]) == 3


def test_refetch_saves_only_the_acked_already_here_jobs_the_store_holds_more_of(tmp_path):
    folder = tmp_path / "checkpoints"
    (folder / "zpracovano").mkdir(parents=True)
    (folder / "zpracovano" / "sito_0of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1]}))
    (folder / "sito_1of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1, 2]}))
    collect = tmp_path / "collect.txt"
    collect.write_text("sito_0of4_ofr_c23: already here, acked\nsito_1of4_ofr_c23: already here, acked\nsito_2of4_ofr_c23: saved 1 records, acked\nsito_3of4_ofr_c23: already here, acked\n")
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1]}, "sito_1of4_ofr_c23": {"finished": True, "records": [1]}, "sito_2of4_ofr_c23": {"finished": True, "records": [1]}})
    assert dict(lamac_api.refetch_results(api, folder, collect, pause=0)) == {
        "sito_0of4_ofr_c23": "saved 1 records",
        "sito_1of4_ofr_c23": "already here",
        "sito_3of4_ofr_c23": "nothing in the store",
    }
    assert not (folder / "sito_2of4_ofr_c23.json").exists()


def test_put_aside_fetches_from_the_store_and_forgets_only_after_the_move(tmp_path, monkeypatch):
    monkeypatch.setattr(lamac_view, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    aside = tmp_path / "checkpoints" / "zpracovano"
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2]}}, aside=aside)
    lamac_view.put_aside("sito_0of4_ofr_c23", api)
    assert api.forgotten == ["sito_0of4_ofr_c23"]
    assert json.loads((aside / "sito_0of4_ofr_c23.json").read_text())["records"] == [1, 2]
    assert not (tmp_path / "checkpoints" / "sito_0of4_ofr_c23.json").exists()


def test_put_aside_prefers_the_store_when_it_got_further(tmp_path, monkeypatch):
    monkeypatch.setattr(lamac_view, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "checkpoints" / "sito_0of4_ofr_c23.json").write_text(json.dumps({"records": [1]}))
    aside = tmp_path / "checkpoints" / "zpracovano"
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2]}}, aside=aside)
    lamac_view.put_aside("sito_0of4_ofr_c23", api)
    assert json.loads((aside / "sito_0of4_ofr_c23.json").read_text())["finished"] is True


def test_put_aside_with_nothing_anywhere_deletes_nothing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(lamac_view, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "lamac_status").mkdir()
    (tmp_path / "lamac_status" / "sito_0of4_ofr_c23.txt").write_text("status")
    api = FakeApi({}, aside=tmp_path / "checkpoints" / "zpracovano")
    lamac_view.put_aside("sito_0of4_ofr_c23", api)
    assert api.forgotten == []
    assert (tmp_path / "lamac_status" / "sito_0of4_ofr_c23.txt").exists()
    assert "nothing deleted" in capsys.readouterr().out


class WireApi(lamac_api.Api):
    """
    The server at the level of requests: the results queue, the checkpoints in the store and the kv batch, every
    request recorded. Acking a message whose checkpoint is not on the disk with its log line fails the test.
    """

    def __init__(self, version: str, folder: Path, checkpoints: dict[str, dict], results: list[tuple[str, dict]]):
        object.__setattr__(self, "server", version)
        object.__setattr__(self, "folder", folder)
        object.__setattr__(self, "kv", {f"voynich/checkpoint/{job}": gzip.compress(json.dumps(state).encode()) for job, state in checkpoints.items()})
        object.__setattr__(self, "queue", {receipt: info for receipt, info in results})
        object.__setattr__(self, "asked", [])
        object.__setattr__(self, "lock", threading.Lock())

    def clone(self):
        return self

    def request(self, method, path, body=None, content_type="application/json", retry=None):
        with self.lock:
            self.asked.append(f"{method} {path}")
            if method == "GET" and path.startswith("/kv/voynich/"):
                if path[4:] not in self.kv:
                    raise lamac_api.urllib.error.HTTPError(path, 404, "Not Found", None, None)
                return self.kv[path[4:]]
            return json.dumps(self.answer(method, path, json.loads(body) if body else None)).encode()

    def answer(self, method, path, body):
        results = f"/queue/sqs/{lamac_api.RESULTS}"
        if path == "/version":
            return self.server
        if path == f"{results}/peek?amount={lamac_api.PEEK_LIMIT}":
            return [{"receipt": r, "topic": "", "content_str": json.dumps(info)} for r, info in self.queue.items()]
        if path == "/kv/?prefix=voynich%2Fcheckpoint%2F":
            return list(self.kv)
        if method == "DELETE" and path.startswith(f"{results}/message/"):
            self.ack(path.rsplit("/", 1)[1])
            return True
        if path == f"{results}/messages/ack":
            assert self.server >= "0.6.22"
            for receipt in body["receipts"]:
                self.ack(receipt)
            return True
        if path == "/kv/_batch":
            for op in body["operations"]:
                assert op["op"] == "delete"
                self.kv.pop(op["key"], None)
            return True
        raise AssertionError(f"unexpected {method} {path}")

    def ack(self, receipt: str) -> None:
        name = self.queue.pop(receipt)["name"]
        assert (self.folder / f"{name}.json").exists(), "acked before the checkpoint was on the disk"
        assert receipt in (self.folder.parent / "results_log.jsonl").read_text(), "acked before the log line"


def many_results(n: int, unfinished: set[int]) -> tuple[dict[str, dict], list[tuple[str, dict]]]:
    checkpoints = {f"sito_{i}of{n}_ofr_c23": {"finished": i not in unfinished, "records": list(range(i % 7 + 1))} for i in range(n)}
    return checkpoints, [(f"r{i}", message(f"sito_{i}of{n}_ofr_c23")) for i in range(n)]


@pytest.mark.parametrize("version", ["0.6.21", "0.6.22"])
def test_collecting_500_results_reads_each_checkpoint_alone_and_acks_only_what_is_on_the_disk(tmp_path, version):
    folder = tmp_path / "checkpoints"
    checkpoints, results = many_results(500, unfinished={3, 250})
    api = WireApi(version, folder, checkpoints, results)
    verdicts = lamac_api.collect_results(api, folder)
    assert verdicts["sito_3of500_ofr_c23"] == "NOT acked: the store's checkpoint is not finished"
    assert sum(v.endswith(", acked") for v in verdicts.values()) == 498
    assert set(api.queue) == {"r3", "r250"}
    reads = ["GET /queue/sqs/voynich_lamac_vysledky/peek?amount=5000", *(f"GET /kv/voynich/checkpoint/sito_{i}of500_ofr_c23" for i in range(500)), "GET /version"]
    if version == "0.6.22":
        assert api.asked == [*reads, "POST /queue/sqs/voynich_lamac_vysledky/messages/ack"]
    else:
        assert api.asked[:502] == reads
        assert len(api.asked) == 502 + 498
        assert all(a.startswith("DELETE /queue/sqs/voynich_lamac_vysledky/message/") for a in api.asked[502:])
    assert len((tmp_path / "results_log.jsonl").read_text().splitlines()) == 498


def test_collecting_a_few_results_reads_their_checkpoints_one_by_one(tmp_path):
    folder = tmp_path / "checkpoints"
    checkpoints, results = many_results(3, unfinished=set())
    api = WireApi("0.6.21", folder, checkpoints, results)
    assert all(v.startswith("saved") for v in lamac_api.collect_results(api, folder).values())
    assert sorted(a for a in api.asked if "checkpoint" in a) == [f"GET /kv/voynich/checkpoint/sito_{i}of3_ofr_c23" for i in range(3)]
    assert api.queue == {}


def test_put_aside_of_many_jobs_reads_each_checkpoint_alone_and_skips_a_job_with_no_checkpoint(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(lamac_view, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    checkpoints, _ = many_results(20, unfinished=set())
    api = WireApi("0.6.21", tmp_path / "checkpoints", checkpoints, [])
    names = [*checkpoints, "sito_nowhere"]
    lamac_view.put_aside_jobs(names, api)
    assert api.asked == [*(f"GET /kv/voynich/checkpoint/{name}" for name in names), "POST /kv/_batch"]
    assert api.kv == {}
    assert all((tmp_path / "checkpoints" / "zpracovano" / f"{name}.json").exists() for name in checkpoints)
    assert "sito_nowhere: no checkpoint here or in the store, nothing moved, nothing deleted" in capsys.readouterr().out


def test_put_aside_with_nothing_anywhere_sends_no_delete(tmp_path, monkeypatch):
    monkeypatch.setattr(lamac_view, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    api = WireApi("0.6.21", tmp_path / "checkpoints", {}, [])
    lamac_view.put_aside_jobs(["sito_nowhere"], api)
    assert api.asked == ["GET /kv/voynich/checkpoint/sito_nowhere"]


def test_checkpoints_due_come_one_by_one_also_when_many_are_due(tmp_path, monkeypatch):
    import gzip
    import time

    monkeypatch.setattr(lamac_view, "CHECKPOINT_CACHE", tmp_path)

    class Store:
        def __init__(self, jobs):
            self.blobs = {job: gzip.compress(json.dumps({"records": [job]}).encode()) for job in jobs}
            self.asked = []

        def checkpoint_jobs(self):
            return list(self.blobs)

        def kv_get_bytes(self, key):
            self.asked.append(key)
            return self.blobs.get(key.rsplit("/", 1)[1])

    few = Store([f"hruba_{i}of4_latin" for i in range(2)])
    assert lamac_view.remote_checkpoints(few, set(), {})["hruba_1of4_latin"] == {"records": ["hruba_1of4_latin"]}
    assert few.asked == ["voynich/checkpoint/hruba_0of4_latin", "voynich/checkpoint/hruba_1of4_latin"]
    few.asked.clear()
    lamac_view.remote_checkpoints(few, set(), {job: time.time() + 60 for job in few.blobs})
    assert few.asked == [], "a copy younger than CACHE_SECONDS is not fetched again"

    import os

    stale = time.time() - lamac_view.STATUSLESS_SECONDS - 1
    for job in few.blobs:
        os.utime(lamac_view.cache_path(job), (stale, stale))
    few.blobs["hruba_0of4_latin"] = gzip.compress(json.dumps({"records": [], "finished": True}).encode())
    assert lamac_view.remote_checkpoints(few, set(), {})["hruba_0of4_latin"]["finished"] is True
    assert len(few.asked) == 2, "unfinished copies without a status are fetched again after STATUSLESS_SECONDS"
    few.asked.clear()
    for job in few.blobs:
        os.utime(lamac_view.cache_path(job), (stale, stale))
    lamac_view.remote_checkpoints(few, set(), {})
    assert few.asked == ["voynich/checkpoint/hruba_1of4_latin"], "a finished copy is not fetched again"

    many = Store([f"hruba_{i}of8_latin" for i in range(8)])
    states = lamac_view.remote_checkpoints(many, {"hruba_7of8_latin"}, {})
    assert many.asked == [f"voynich/checkpoint/hruba_{i}of8_latin" for i in range(7)] and len(states) == 7


def test_checkpoint_states_never_read_the_checkpoint_prefix_with_values(tmp_path, monkeypatch):
    import gzip

    monkeypatch.setattr(lamac_view, "CHECKPOINT_CACHE", tmp_path / "cache")
    monkeypatch.setattr(lamac_view, "DATA", tmp_path)
    jobs = [f"hruba_{i}of8_latin" for i in range(8)]
    api = WireApi("0.6.22", tmp_path / "checkpoints", {job: {"records": [job]} for job in jobs}, [])
    monkeypatch.setattr(lamac_view, "store", lambda: lamac_view.StoreView(api=api, counts={}, statuses={}, machines={}, inflight={}, heartbeats={}, waiting=[], in_flight=[]))
    states = lamac_view.checkpoint_states(set())
    assert sorted(states) == jobs
    assert not any("values=1" in a for a in api.asked if "checkpoint" in a)
    assert sorted(api.asked) == sorted(["GET /kv/?prefix=voynich%2Fcheckpoint%2F", *(f"GET /kv/voynich/checkpoint/{job}" for job in jobs)])
    with pytest.raises(ValueError):
        api.kv_values("voynich/checkpoint/")


