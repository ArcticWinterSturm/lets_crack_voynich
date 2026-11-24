import os
import sys
import gzip
import json
import time
import shlex
import subprocess
import http.client
import urllib.error
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

import pytest

import box.job
import lamac_queue as queue
from box import memory
from pool import lamac_api
from box.job import push_due
from box.job import PUSH_EVERY
from lamac_queue import Runner
from box.job import piece_suffix
from box.job import TAKEN_ELSEWHERE
from box.job import pull_checkpoint
from box.job import push_checkpoint_bytes


ARCHIVED_FAMILIES = ("jadro:", "sito:", "teorie:", "hruba:", "kostra_p1:", "kostra_p2:", "kostra_p3:")


@pytest.fixture(autouse=True)
def archived_prefixes_as_data(monkeypatch):
    """
    The runner's mechanics are tested on job lines of families archived in phase 1b of the refactor (their names,
    topics and memory); the runner itself launches only the prefixes of SCRIPTS, so these tests register them.
    """
    for prefix in ARCHIVED_FAMILIES:
        monkeypatch.setitem(queue.SCRIPTS, prefix, f"{prefix.rstrip(':')}_archived.py")


def test_a_line_without_a_known_prefix_goes_to_the_dlq_and_is_never_launched(data_dir):
    api = FakeApi()
    api.add("verdict: --job verdict_A_page_latin_00 --lang latin")
    api.add("--variant states64 --lang latin")
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=3)
    r.round()
    assert [d["code"] for d in api.dlq] == [queue.UNRUNNABLE, queue.UNRUNNABLE]
    assert all("no script for" in d["traceback"] for d in api.dlq)
    assert [j.name for j, _ in procs] == ["jadro_letter_ofr"]


def test_job_name_families():
    assert queue.job_name(["teorie:", "--open", "2", "--out", "13", "--state", "pageline", "--lang", "ofr", "--sample", "6"]) == "teorie_o2_v13_pageline_s6_ofr"
    assert queue.job_name(["hruba:", "--shard", "3", "--shards", "8", "--lang", "italianmed"]) == "hruba_3of8_italianmed"
    assert queue.job_name(["thread_envelope:", "run", "--part", "7", "--parts", "40", "--job", "thread_envelope_0007"]) == "thread_envelope_0007"
    assert queue.job_name(["dial_sieve:", "run", "--anchor", "f66r.54", "--part", "3", "--parts", "600", "--job", "dial_sieve_0003"]) == "dial_sieve_0003"
    assert queue.SCRIPTS["dial_sieve:"] == "analysis/kolo/dial_sieve.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["dial_sieve:"]).is_file()
    assert queue.job_name(["dial_sweep:", "run", "--anchor", "f66r.54", "--part", "3", "--parts", "200", "--job", "dial_sweep_0003"]) == "dial_sweep_0003"
    assert queue.SCRIPTS["dial_sweep:"] == "analysis/kolo/dial_sweep.py"
    assert queue.job_name(["dial_sweep:", "grow", "--part", "7", "--parts", "100", "--job", "dial_sweep_grow_0007"]) == "dial_sweep_grow_0007"
    assert (queue.CODE_DIR / queue.SCRIPTS["dial_sweep:"]).is_file()
    assert queue.job_name(["bench_sieve:", "run", "--part", "5", "--parts", "400", "--job", "bench_sieve_0005"]) == "bench_sieve_0005"
    assert queue.SCRIPTS["bench_sieve:"] == "bruteforcers/short_programs/bench_sieve.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["bench_sieve:"]).is_file()
    assert queue.job_name(["reader_sweep:", "run", "--part", "5", "--parts", "263", "--job", "reader_sweep_0005"]) == "reader_sweep_0005"
    assert queue.SCRIPTS["reader_sweep:"] == "analysis/slovo/reader_sweep.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["reader_sweep:"]).is_file()
    assert queue.job_name(["state_sweep:", "run", "--part", "5", "--parts", "631", "--job", "state_sweep_0005"]) == "state_sweep_0005"
    assert queue.SCRIPTS["state_sweep:"] == "analysis/slovo/state_sweep.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["state_sweep:"]).is_file()
    assert queue.job_name(["state_more:", "run", "--part", "5", "--parts", "761", "--job", "state_more_0005"]) == "state_more_0005"
    assert queue.SCRIPTS["state_more:"] == "analysis/slovo/state_more.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["state_more:"]).is_file()
    assert queue.job_name(["untwist_sweep:", "run", "--part", "5", "--parts", "1201", "--job", "untwist_sweep_0005"]) == "untwist_sweep_0005"
    assert queue.SCRIPTS["untwist_sweep:"] == "analysis/slovo/untwist_sweep.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["untwist_sweep:"]).is_file()
    assert queue.job_name(["untwist_tongues:", "run", "--part", "5", "--parts", "1451", "--job", "untwist_tongues_0005"]) == "untwist_tongues_0005"
    assert queue.SCRIPTS["untwist_tongues:"] == "analysis/slovo/untwist_tongues.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["untwist_tongues:"]).is_file()
    assert queue.job_name(["autokey_orders:", "run", "--part", "5", "--job", "autokey_orders_00005"]) == "autokey_orders_00005"
    assert queue.SCRIPTS["autokey_orders:"] == "analysis/slovo/autokey_orders.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["autokey_orders:"]).is_file()
    assert queue.job_name(["last_orders:", "run", "--part", "5", "--job", "last_orders_0005"]) == "last_orders_0005"
    assert queue.SCRIPTS["last_orders:"] == "analysis/slovo/last_orders.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["last_orders:"]).is_file()
    assert queue.job_name(["round_trip:", "run", "--steps", "1,2", "--part", "5", "--parts", "300", "--job", "round_trip_s12_0005"]) == "round_trip_s12_0005"
    assert queue.SCRIPTS["round_trip:"] == "bruteforcers/short_programs/round_trip.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["round_trip:"]).is_file()
    assert queue.job_name(["round_trip_prefix:", "run", "--batch", "mark3", "--part", "5", "--parts", "120", "--job", "round_trip_prefix_mark3_0005"]) == "round_trip_prefix_mark3_0005"
    assert queue.job_name(["round_trip_prefix:", "run", "--batch", "two1pair", "--part", "7", "--parts", "90", "--job", "round_trip_prefix_two1pair_0007"]) == "round_trip_prefix_two1pair_0007"
    assert queue.SCRIPTS["round_trip_prefix:"] == "bruteforcers/short_programs/round_trip_prefix.py"
    assert (queue.CODE_DIR / queue.SCRIPTS["round_trip_prefix:"]).is_file()
    assert queue.job_name(["dial_sweep:", "run", "--chained", "--part", "11", "--parts", "120", "--job", "dial_sweep_chain_0011"]) == "dial_sweep_chain_0011"
    assert queue.job_name(["jadro:", "--unit", "syllable", "--lang", "ofr"]) == "jadro_syllable_ofr"
    assert queue.job_name(["verdict:", "--test", "read", "--program", "k3 prev whole + next next proj_above", "--job", "verdict_A_page_latin_00", "--lang", "latin"]) == "verdict_A_page_latin_00"
    assert "verdict:" not in queue.SCRIPTS
    assert queue.job_name(["--variant", "states64", "--lang", "latin", "--part", "kontrola"]) == "states64_latin_kontrola"


@dataclass
class FakeApi:
    """The queue and the store in memory, with the same methods as lamac_api.Api."""

    host: str = "here"
    url: str = "fake"
    visible: list[tuple[str, str, str]] = field(default_factory=list)
    in_flight: dict[str, tuple[str, str]] = field(default_factory=dict)
    kv: dict[str, object] = field(default_factory=dict)
    acked: list[str] = field(default_factory=list)
    dlq: list[dict] = field(default_factory=list)
    results: list[dict] = field(default_factory=list)
    prio: dict | None = None
    checkpoints: dict[str, dict] = field(default_factory=dict)
    metric_calls: list[tuple] = field(default_factory=list)
    metric_error: Exception | None = None
    current_error: Exception | None = None
    current_asked: int = 0
    prefix_reads: list[str] = field(default_factory=list)

    def increment_metric(self, name, value=1, tags=None):
        if self.metric_error is not None:
            raise self.metric_error
        self.metric_calls.append((name, value, tags))

    def add(self, line: str) -> str:
        receipt = f"r{len(self.visible) + len(self.in_flight) + len(self.acked)}"
        self.visible.append((receipt, line, lamac_api.topic_of(line)))
        return receipt

    def take_job(self, topic):
        for i, (receipt, line, t) in enumerate(self.visible):
            if t == topic:
                self.visible.pop(i)
                self.in_flight[receipt] = (line, t)
                return receipt, line
        return None

    def priority(self):
        return self.prio or {"topics": ["cpu", "hruba", "hruba_v2", "sito", "pomalu"], "pomalu": []}

    def requeue_as(self, receipt, line, topic):
        self.ack(receipt)
        new = f"q{len(self.visible) + len(self.in_flight) + len(self.acked)}"
        self.visible.append((new, line, topic))
        return new

    def ack(self, receipt):
        if receipt not in self.in_flight:
            return False
        del self.in_flight[receipt]
        self.acked.append(receipt)
        return True

    def put_back(self, receipt):
        if receipt not in self.in_flight:
            return False
        line, t = self.in_flight.pop(receipt)
        self.visible.append((receipt, line, t))
        return True

    def mark_inflight(self, job, receipt, pid, started, line="", topic="", expected_mb=None):
        self.kv[f"voynich/inflight/{job}"] = {"receipt": receipt, "host": self.host, "pid": pid, "started": started, "line": line, "topic": topic, "expected_mb": expected_mb}
        self.beat(job)

    def beat(self, job):
        self.kv[f"voynich/heartbeat/{job}"] = time.time()

    def machine_beat(self, slots, running, available_mb, all_cores, state="running", nice=None, metric_at=None, metric_cores=None, cores=None, version=None, release=None, mem_skipped=None):
        self.kv[f"voynich/machine/{self.host}"] = {"time": time.time(), "slots": slots, "running": running, "available_mb": available_mb, "all_cores": all_cores, "state": state, "nice": nice, "metric_at": metric_at, "metric_cores": metric_cores, "version": version, "release": release, "mem_skipped": mem_skipped}

    def runner_setting(self, name):
        value = self.kv.get(f"voynich/{name}/{self.host}")
        return value["value"] if value else None

    def set_runner_setting(self, name, value):
        self.kv[f"voynich/{name}/{self.host}"] = {"value": value, "time": "t"}

    def is_paused(self):
        return f"voynich/paused/{self.host}" in self.kv

    def set_paused(self, paused, by="pause"):
        if paused:
            self.kv[f"voynich/paused/{self.host}"] = {"time": "t", "by": by}
        else:
            self.kv.pop(f"voynich/paused/{self.host}", None)

    def put_log(self, text):
        self.kv[f"voynich/log/{self.host}"] = text

    def runner_log(self, host):
        return self.kv.get(f"voynich/log/{host}")

    def current_release(self):
        self.current_asked += 1
        if self.current_error is not None:
            raise self.current_error
        version = self.kv.get("voynich/code/current")
        manifest = self.kv.get(f"voynich/code/{version}/manifest") if version else None
        return {"version": version, "seq": manifest.get("seq")} if isinstance(manifest, dict) else None

    def fetch_bundle(self, version):
        return self.kv.get(f"voynich/code/{version}"), self.kv.get(f"voynich/code/{version}/manifest")

    def take_all(self, topic):
        taken = []
        while (job := self.take_job(topic)) is not None:
            taken.append(job)
        return taken

    def heartbeat(self, job):
        return self.kv.get(f"voynich/heartbeat/{job}")

    def heartbeats(self):
        prefix = "voynich/heartbeat/"
        return {k[len(prefix):]: v for k, v in self.kv.items() if k.startswith(prefix)}

    def inflight_record(self, job):
        return self.kv.get(f"voynich/inflight/{job}")

    def inflight(self):
        prefix = "voynich/inflight/"
        return {k[len(prefix):]: v for k, v in self.kv.items() if k.startswith(prefix)}

    def clear_inflight(self, job):
        self.kv.pop(f"voynich/inflight/{job}", None)
        self.kv.pop(f"voynich/heartbeat/{job}", None)

    def put_status(self, job, text):
        self.kv[f"voynich/status/{job}"] = {"host": self.host, "time": time.time(), "text": text}

    def kv_get(self, key):
        return self.kv.get(key)

    def kv_put(self, key, value, ttl=None):
        self.kv[key] = value

    def kv_delete(self, key):
        self.kv.pop(key, None)

    def kv_values_by_name(self, prefix):
        self.prefix_reads.append(prefix)
        return {k[len(prefix):]: v for k, v in self.kv.items() if k.startswith(prefix)}

    def call(self, method, path, body=None, content_type="application/json"):
        assert method == "POST" and path.endswith("/messages"), (method, path)
        receipts = []
        for m in body:
            receipts.append(f"l{len(self.visible) + len(self.in_flight) + len(self.acked)}")
            self.visible.append((receipts[-1], m["content"], m["topic"]))
        return {"receipts": receipts}

    defer = lamac_api.Api.defer
    take_due = lamac_api.Api.take_due

    def expire(self, topic):
        """The visibility timeout of every in-flight message of the topic runs out."""
        for receipt, (line, t) in list(self.in_flight.items()):
            if t == topic:
                self.put_back(receipt)

    def checkpoint_finished(self, job):
        return bool(self.checkpoints.get(job, {}).get("finished"))

    def checkpoint_state(self, job):
        return self.checkpoints.get(job)

    def put_checkpoint_bytes(self, job, data):
        self.checkpoints[job] = json.loads(data)

    def post_result(self, name, line, status):
        self.results.append({"name": name, "line": line, "status": status})
        return f"v{len(self.results)}"

    def dead_letter(self, name, line, code, traceback):
        self.dlq.append({"name": name, "line": line, "code": code, "traceback": traceback})
        return f"d{len(self.dlq)}"

    def send_command(self, host, command, job=None):
        order = {"id": f"{host}-1", "command": command, "job": job if command == "stop" else None, "time": "t"}
        if command == "deploy":
            order["version"] = job
        if command in ("nice", "slots"):
            order["value"] = job
        self.kv[f"voynich/command/{host}"] = order
        return order

    def command(self):
        return self.kv.get(f"voynich/command/{self.host}")

    def ack_command(self, order, text):
        self.kv[f"voynich/command_ack/{self.host}"] = {**order, "text": text}
        self.kv.pop(f"voynich/command/{self.host}", None)


class FakeProc:
    def __init__(self, pid: int):
        self.pid = pid
        self.returncode = None

    def poll(self):
        return self.returncode


@pytest.fixture
def data_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(queue, "LAUNCH_SETTLE_SECONDS", 0)
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "lamac_status").mkdir()
    monkeypatch.chdir(tmp_path)
    return tmp_path


def runner(api, slots=2, tables=False, free_mb=None, rss=None):
    procs = []

    def fake_launch(job, python):
        proc = FakeProc(1000 + len(procs))
        procs.append((job, proc))
        return proc

    r = Runner(api, slots, "python", tables if isinstance(tables, list) else (["hruba"] if tables else []), launch=fake_launch, mem_floor_mb=1200, free_mb=free_mb or (lambda: 8000), reap_every=0, rss=rss or (lambda pid: None))
    return r, procs


def test_takes_jobs_up_to_the_slots_and_marks_them_in_flight(data_dir):
    api = FakeApi()
    for line in ("jadro: --unit letter --lang ofr", "jadro: --unit syllable --lang ofr", "teorie: --open 2 --out 13 --lang ofr"):
        api.add(line)
    r, procs = runner(api, slots=2)
    r.round()
    assert [j.name for j, _ in procs] == ["jadro_letter_ofr", "jadro_syllable_ofr"]
    assert set(api.inflight()) == {"jadro_letter_ofr", "jadro_syllable_ofr"}
    assert len(api.visible) == 1 and len(api.in_flight) == 2


def test_without_tables_the_brute_force_stays_in_the_queue(data_dir):
    api = FakeApi()
    api.add("hruba: --shard 0 --shards 4 --lang latin")
    r, procs = runner(api, slots=2, tables=False)
    r.round()
    assert procs == [] and len(api.visible) == 1
    r2, procs2 = runner(api, slots=2, tables=True)
    r2.round()
    assert [j.name for j, _ in procs2] == ["hruba_0of4_latin"]


def test_finished_job_is_acked_and_failed_job_put_back(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    r, procs = runner(api, slots=2)
    r.round()
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    procs[0][1].returncode = 0
    procs[1][1].returncode = -queue.signal.SIGKILL
    r.round()
    assert api.acked == ["r0"]
    assert [line for _, line, _ in api.visible] == ["jadro: --unit syllable --lang ofr"]
    assert api.inflight() == {} and len(procs) == 2
    assert api.results[0]["name"] == "jadro_letter_ofr" and api.results[0]["line"] == "jadro: --unit letter --lang ofr"
    r.failed_at["jadro_syllable_ofr"] = 0
    r.round()
    assert len(procs) == 3


def test_traceback_goes_to_the_dead_letter_queue(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api)
    r.round()
    (data_dir / "pool").mkdir()
    (data_dir / "pool" / "lamac_jadro_letter_ofr.err").write_text("Traceback (most recent call last):\n  File x\nValueError: boom\n")
    procs[0][1].returncode = 1
    r.round()
    assert api.visible == [] and api.acked == ["r0"] and api.inflight() == {}
    assert api.dlq[0]["name"] == "jadro_letter_ofr" and api.dlq[0]["code"] == 1 and "ValueError: boom" in api.dlq[0]["traceback"]
    assert api.dlq[0]["line"] == "jadro: --unit letter --lang ofr"


def test_already_finished_checkpoint_is_acked_with_a_result_without_running(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    api.checkpoints["jadro_letter_ofr"] = {"finished": True}
    r, procs = runner(api)
    r.round()
    assert procs == [] and api.acked == ["r0"] and api.results[0]["name"] == "jadro_letter_ofr"


def test_reaper_puts_back_a_job_whose_heartbeat_is_gone(data_dir):
    api = FakeApi()
    receipt = api.add("teorie: --open 2 --out 13 --lang ofr")
    api.take_job("cpu")
    api.kv["voynich/inflight/teorie_o2_v13_page_ofr"] = {"receipt": receipt, "host": "deadhost", "pid": 1, "started": "x"}
    r, procs = runner(api, slots=0)
    r.round()
    assert [rc for rc, _, _ in api.visible] == [receipt] and api.inflight() == {}


def test_reaper_keeps_a_live_local_job_and_refreshes_its_heartbeat(data_dir):
    api = FakeApi()
    receipt = api.add("teorie: --open 2 --out 13 --lang ofr")
    api.take_job("cpu")
    api.kv["voynich/inflight/teorie_o2_v13_page_ofr"] = {"receipt": receipt, "host": "here", "pid": os.getpid(), "started": "x"}
    r, procs = runner(api, slots=0)
    r.round()
    assert api.visible == [] and api.heartbeat("teorie_o2_v13_page_ofr") is not None


def test_heartbeat_and_machine_record(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api)
    r.round()
    r.round()
    assert api.heartbeat("jadro_letter_ofr") is not None
    assert api.kv["voynich/machine/here"]["running"] == 1 and api.kv["voynich/machine/here"]["slots"] == 2


def finish_locally(data_dir, api, state):
    """One job launched, its checkpoint written only onto this disk, the child ended with exit code 0."""
    receipt = api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps(state))
    procs[0][1].returncode = 0
    return r, receipt


def test_a_finished_copy_only_on_this_disk_is_pushed_into_the_store_and_then_acked(data_dir, capsys):
    """18 Oct 2026: seam_constraints wrote only the disk, the runner acked by it and collect found nothing."""
    api = FakeApi()
    r, receipt = finish_locally(data_dir, api, {"finished": True, "families": [1]})
    r.round()
    assert api.checkpoints["jadro_letter_ofr"] == {"finished": True, "families": [1]}
    assert api.acked == [receipt] and api.results[0]["name"] == "jadro_letter_ofr" and api.inflight() == {}
    assert "finished only on this disk, pushed into the store" in capsys.readouterr().out


def test_a_failed_push_of_the_local_copy_is_not_acked_and_the_message_goes_back(data_dir, capsys):
    api = FakeApi()

    def refused(job, data):
        raise urllib.error.URLError("api down")

    api.put_checkpoint_bytes = refused
    r, receipt = finish_locally(data_dir, api, {"finished": True})
    r.round()
    assert api.acked == [] and api.results == [] and api.inflight() == {}
    assert [rc for rc, _, _ in api.visible] == [receipt]
    out = capsys.readouterr().out
    assert "push into the store failed (URLError" in out and "not acked" in out
    assert "ended without a finished checkpoint in the store, put back into the queue" in out


def test_a_push_the_store_does_not_read_back_finished_is_not_acked(data_dir, capsys):
    api = FakeApi()
    api.put_checkpoint_bytes = lambda job, data: None
    r, receipt = finish_locally(data_dir, api, {"finished": True})
    r.round()
    assert api.acked == [] and [rc for rc, _, _ in api.visible] == [receipt]
    assert "the store does not read back finished" in capsys.readouterr().out


def test_an_unfinished_or_put_aside_local_copy_is_not_pushed_nor_acked(data_dir):
    api = FakeApi()
    r, receipt = finish_locally(data_dir, api, {"finished": False})
    (data_dir / "checkpoints" / "zpracovano").mkdir()
    (data_dir / "checkpoints" / "zpracovano" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    r.round()
    assert api.checkpoints == {} and api.acked == [] and [rc for rc, _, _ in api.visible] == [receipt]


def test_an_adopted_job_finished_only_on_this_disk_whose_push_fails_goes_back(data_dir):
    api = FakeApi()
    receipt = api.add("jadro: --unit letter --lang ofr")
    api.take_job("cpu")
    api.kv["voynich/inflight/jadro_letter_ofr"] = {"receipt": receipt, "host": "here", "pid": 999999, "started": "x"}
    api.put_checkpoint_bytes = lambda job, data: (_ for _ in ()).throw(OSError("api down"))
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    r, _ = runner(api, slots=0)
    r.adopt_running()
    r.round()
    assert api.acked == [] and api.results == [] and [rc for rc, _, _ in api.visible] == [receipt]


def test_checkpoint_progress_orders_states():
    assert lamac_api.checkpoint_progress({"finished": True}) > lamac_api.checkpoint_progress({"done": {"a": 1, "b": 2}, "phase": {"move": 5}})
    assert lamac_api.checkpoint_progress({"done": {"a": 1}, "phase": {"move": 900}}) < lamac_api.checkpoint_progress({"done": {"a": 1, "b": 2}, "phase": {"move": 5}})
    assert lamac_api.checkpoint_progress({"records": [1, 2, 3]}) > lamac_api.checkpoint_progress({"records": [1]})


def test_pull_checkpoint_takes_the_further_remote_copy(tmp_path: Path, monkeypatch):
    class Store:
        def __init__(self, data):
            self.data = data

        def fetch_checkpoint(self, job):
            return self.data

    cp = tmp_path / "job.json"
    cp.write_text(json.dumps({"done": {"a": 1}, "phase": {"move": 10}}))
    monkeypatch.setattr(box.job, "_REMOTE", Store(json.dumps({"done": {"a": 1, "b": 2}, "phase": {"move": 3}}).encode()))
    pull_checkpoint(cp)
    assert len(json.loads(cp.read_text())["done"]) == 2
    monkeypatch.setattr(box.job, "_REMOTE", Store(json.dumps({"done": {}, "phase": {"move": 999}}).encode()))
    pull_checkpoint(cp)
    assert len(json.loads(cp.read_text())["done"]) == 2
    monkeypatch.setattr(box.job, "_REMOTE", None)
    pull_checkpoint(cp)


def test_runner_adopts_jobs_its_machine_already_runs(data_dir):
    api = FakeApi()
    receipt = api.add("teorie: --open 2 --out 13 --lang ofr")
    api.take_job("cpu")
    api.kv["voynich/inflight/teorie_o2_v13_page_ofr"] = {"receipt": receipt, "host": "here", "pid": os.getpid(), "started": "x"}
    api.kv["voynich/inflight/other_job"] = {"receipt": "rX", "host": "elsewhere", "pid": 1, "started": "x"}
    api.beat("other_job")
    r, procs = runner(api, slots=1)
    r.adopt_running()
    assert list(r.running) == ["teorie_o2_v13_page_ofr"]
    r.round()
    assert api.heartbeat("teorie_o2_v13_page_ofr") is not None and procs == []
    r.running["teorie_o2_v13_page_ofr"].proc.pid = 999999
    api.kv["voynich/inflight/teorie_o2_v13_page_ofr"]["pid"] = 999999
    r.round()
    assert api.visible == [] and [j.name for j, _ in procs] == ["teorie_o2_v13_page_ofr"]
    assert api.inflight()["teorie_o2_v13_page_ofr"]["pid"] == procs[0][1].pid


def test_adopted_job_that_finished_is_acked_with_a_result(data_dir):
    api = FakeApi()
    receipt = api.add("jadro: --unit letter --lang ofr")
    api.take_job("cpu")
    api.kv["voynich/inflight/jadro_letter_ofr"] = {"receipt": receipt, "host": "here", "pid": os.getpid(), "started": "x"}
    r, _ = runner(api, slots=1)
    r.adopt_running()
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    r.running["jadro_letter_ofr"].proc.pid = 999999
    api.kv["voynich/inflight/jadro_letter_ofr"]["pid"] = 999999
    r.round()
    assert api.acked == [receipt] and api.results[0]["name"] == "jadro_letter_ofr"
    assert api.already_finished_results == [] if hasattr(api, "already_finished_results") else True


def test_memory_floor_stops_launching(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "LAUNCH_SETTLE_SECONDS", 0)
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    memory = [3000, 3000, 900]
    r, procs = runner(api, slots=2, free_mb=lambda: memory.pop(0) if memory else 900)
    r.round()
    assert [j.name for j, _ in procs] == ["jadro_letter_ofr"]
    assert len(api.visible) == 1


def test_tagged_brute_force_has_its_own_name_and_topic():
    from pool import lamac_api
    assert queue.job_name(["hruba:", "--shard", "1", "--shards", "12", "--lang", "ofr", "--tag", "v2", "--tables", "x.jsonl"]) == "hruba_1of12_ofr_v2"
    assert lamac_api.topic_of("hruba: --shard 1 --shards 12 --lang ofr --tag v2 --tables x.jsonl") == "hruba_v2"
    assert lamac_api.topic_of("hruba: --shard 1 --shards 12 --lang ofr") == "hruba"
    assert lamac_api.topic_of("jadro: --unit letter --lang ofr") == "cpu"


def test_table_topics_follow_the_files(tmp_path, monkeypatch):
    monkeypatch.setattr(queue, "PROGRAMS_FILE", tmp_path / "none.jsonl")
    v2 = tmp_path / "v2.jsonl"
    v2.write_text("")
    monkeypatch.setenv("VOYNICH_TABLES_V2", str(v2))
    assert queue.table_topics() == ["hruba_v2"]


def test_sieve_job_name_and_topic(tmp_path, monkeypatch):
    from pool import lamac_api
    assert queue.job_name(["sito:", "--shard", "2", "--shards", "12", "--lang", "ofr", "--cuts", "23+12"]) == "sito_2of12_ofr_c23-12_m3"
    assert queue.job_name(["sito:", "--plant", "k2 below proj_below", "--shard", "0", "--shards", "1800", "--lang", "ofr", "--cuts", "23"]) == "sito_plant_0of1800_ofr_c23_m3"
    assert lamac_api.topic_of("sito: --shard 2 --shards 12 --lang ofr --cuts 23+12") == "sito"
    lst = tmp_path / "list.jsonl"
    lst.write_text("")
    monkeypatch.setattr(queue, "PROGRAMS_FILE", lst)
    assert queue.table_topics() == ["hruba", "sito"]


def test_stopped_job_goes_back_without_cooldown(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    procs[0][1].returncode = queue.STOPPED
    r.round()
    assert api.acked == [] and "jadro_letter_ofr" not in r.failed_at
    assert len(procs) == 2 and api.visible == [] and set(api.inflight()) == {"jadro_letter_ofr"}


def test_drain_puts_everything_back(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 0)
    monkeypatch.setattr(queue.os, "kill", lambda pid, sig: None)
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    r, procs = runner(api, slots=2)
    r.round()
    procs[0][1].returncode = queue.STOPPED
    r.drain()
    assert r.running == {} and len(api.visible) == 2 and api.inflight() == {}


def test_priority_orders_topics_and_slows_a_family(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("sito: --shard 0 --shards 12 --lang ofr --cuts 23")
    api.visible[-1] = (api.visible[-1][0], api.visible[-1][1], "sito")
    api.add("teorie: --open 2 --out 13 --lang ofr")
    api.prio = {"topics": ["sito", "cpu", "pomalu"], "pomalu": ["teorie_"]}
    r, procs = runner(api, slots=1, tables=["sito"])
    r.round()
    assert [j.name for j, _ in procs] == ["sito_0of12_ofr_c23_m3"]
    r2, procs2 = runner(api, slots=3, tables=["sito"])
    r2.round()
    names = [j.name for j, _ in procs2]
    assert "jadro_letter_ofr" in names and "teorie_o2_v13_page_ofr" in names
    assert any(t == "pomalu" for _, _, t in api.visible) or api.in_flight


def test_reaper_survives_a_record_whose_message_is_gone(data_dir):
    api = FakeApi()
    api.kv["voynich/inflight/ghost_job"] = {"receipt": "nope", "host": "deadhost", "pid": 1, "started": "x"}
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    assert "ghost_job" not in api.inflight() and [j.name for j, _ in procs] == ["jadro_letter_ofr"]


def test_finished_in_the_store_counts(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.checkpoints["jadro_letter_ofr"] = {"finished": True}
    api.kv["voynich/status/jadro_letter_ofr"] = {"host": "x", "time": 0, "text": "hotovo text"}
    r, procs = runner(api)
    r.round()
    assert procs == [] and api.acked == ["r0"] and api.results[0]["status"] == "hotovo text"


def test_stop_order_signals_the_job_and_is_answered(data_dir):
    api = FakeApi()
    api.add("jadro: --unit states64 --lang ofr")
    r, procs = runner(api, slots=1)
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.round()
    api.send_command("here", "stop", "jadro_states64_ofr")
    assert r.obey() is None
    assert sent == [(1000, queue.signal.SIGTERM)]
    assert api.kv["voynich/command_ack/here"]["text"].startswith("SIGTERM sent to jadro_states64_ofr")
    assert "jadro_states64_ofr" in r.failed_at
    assert "voynich/command/here" not in api.kv
    procs[0][1].returncode = queue.STOPPED
    r.round()
    assert [line for _, line, _ in api.visible] == ["jadro: --unit states64 --lang ofr"]


def test_stop_order_for_a_job_not_here_is_refused(data_dir):
    api = FakeApi()
    r, _ = runner(api)
    api.send_command("here", "stop", "nothing")
    assert r.obey() is None
    assert api.kv["voynich/command_ack/here"]["text"] == "nothing is not running here"


def test_restart_order_asks_for_an_exec_and_drain_for_an_exit(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 0)
    api = FakeApi()
    api.add("jadro: --unit states64 --lang ofr")
    r, procs = runner(api, slots=1)
    r.kill = lambda pid, sig: None
    r.round()
    api.send_command("here", "restart")
    assert r.obey() == "exec"
    assert api.kv["voynich/command_ack/here"]["command"] == "restart"
    assert len(r.running) == 1
    api.send_command("here", "drain")
    monkeypatch.setattr(queue.os, "kill", lambda pid, sig: None)
    assert r.obey() == "exit"
    assert r.running == {}
    assert [line for _, line, _ in api.visible] == ["jadro: --unit states64 --lang ofr"]


def test_order_for_another_machine_is_ignored(data_dir):
    api = FakeApi()
    r, _ = runner(api)
    api.send_command("elsewhere", "drain")
    assert r.obey() is None
    assert "voynich/command/elsewhere" in api.kv


def test_test_topic_is_offered_everywhere_and_taken_first_when_the_priority_says_so(data_dir):
    api = FakeApi()
    api.add("jadro: --unit states64 --lang ofr")
    api.visible.append(("t1", "sito: --plant k2 --shard 0 --shards 1800 --lang ofr --cuts 23", "test"))
    api.prio = {"topics": ["test", "sito", "cpu", "pomalu"], "pomalu": []}
    r, procs = runner(api, slots=1)
    r.round()
    assert [job.name for job, _ in procs] == ["sito_plant_0of1800_ofr_c23_m3"]


def test_adopted_child_is_reaped_with_its_exit_code(monkeypatch):
    calls = []
    monkeypatch.setattr(queue.os, "waitpid", lambda pid, flags: calls.append(pid) or (pid, 4 << 8))
    adopted = queue.Adopted(4242, "x", lambda name: False)
    assert adopted.poll() == queue.STOPPED and calls == [4242]
    assert adopted.poll() == queue.STOPPED and calls == [4242]


def test_adopted_stranger_is_watched_by_pid(monkeypatch):
    def not_ours(pid, flags):
        raise ChildProcessError
    monkeypatch.setattr(queue.os, "waitpid", not_ours)
    monkeypatch.setattr(queue, "pid_alive", lambda pid: pid == "7")
    assert queue.Adopted(7, "x", lambda name: False).poll() is None
    assert queue.Adopted(8, "x", lambda name: True).poll() == 0
    assert queue.Adopted(9, "x", lambda name: False).poll() == queue.VANISHED


def test_adopt_settles_a_job_that_ended_meanwhile(monkeypatch):
    api = FakeApi()
    api.add("jadro: --unit states64 --lang ofr")
    receipt, line = api.take_job("cpu")
    api.mark_inflight("jadro_states64_ofr", receipt, 4242, "t")
    monkeypatch.setattr(queue.os, "waitpid", lambda pid, flags: (pid, queue.STOPPED << 8))
    r, _ = runner(api, slots=1)
    r.adopt_running()
    assert "jadro_states64_ofr" in r.running
    r.settle_ended()
    assert r.running == {} and [l for _, l, _ in api.visible] == [line] and "voynich/inflight/jadro_states64_ofr" not in api.kv


def test_a_job_of_test_adopted_after_a_re_exec_keeps_its_topic_and_its_line(data_dir, monkeypatch):
    """26 Oct 2026: the runner re-executed on a deploy adopted label_readback_4_plant_00 as Job([]) under `cpu`; the
    first job of `test` made it yield (killed without a checkpoint) and a finished one went out with an empty line."""
    line = "label_readback: run --hands 4 --texts plant --body rest --searches real wheel:1 wheel:2 --job label_readback_4_plant_00"
    name = "label_readback_4_plant_00"
    api = FakeApi(prio={"topics": ["test", "cpu", "pomalu"], "pomalu": []})
    api.visible.append(("t0", line, "test"))
    before, procs = runner(api, slots=1)
    before.round()
    assert [j.name for j, _ in procs] == [name]
    alive = {str(procs[0][1].pid)}

    def not_our_child(pid, flags):
        raise ChildProcessError

    monkeypatch.setattr(queue.os, "waitpid", not_our_child)
    monkeypatch.setattr(queue, "pid_alive", lambda pid: pid in alive)
    after, launched = runner(api, slots=1)
    sent = []
    after.kill = lambda pid, sig: sent.append((pid, sig))
    after.processes = lambda: {}
    after.adopt_running()
    assert after.running[name].topic == "test" and after.running[name].job.args == shlex.split(line)
    api.visible.append(("t1", line.replace("plant_00", "plant_01"), "test"))
    after.round()
    assert sent == [] and not after.running[name].stopping and launched == [] and [r for r, _, _ in api.visible] == ["t1"]
    api.checkpoints[name] = {"finished": True}
    alive.clear()
    after.round()
    assert api.acked == ["t0"] and api.results[0]["name"] == name and api.results[0]["line"] == line


def test_inflight_is_read_once_per_reap_interval(tmp_path, monkeypatch):
    """The in-flight records are read from the store once in reap_every seconds, not three times a round."""
    monkeypatch.chdir(tmp_path)
    api = FakeApi()
    api.add("hruba: --shard 0 --shards 4 --lang ofr")
    r, procs = runner(api, slots=2)
    r.reap_every = 1000
    reads = []
    original = api.inflight
    api.inflight = lambda: (reads.append(1), original())[1]
    r.round()
    r.round()
    r.round()
    assert len(reads) == 1


def test_checkpoint_push_is_throttled_per_job(monkeypatch):
    """At most one push a minute per job; a forced push (phase end, stop) always goes."""
    monkeypatch.setattr(box.job, "PUSHED_AT", {})
    now = [1000.0]
    monkeypatch.setattr(box.job.time, "time", lambda: now[0])
    assert push_due("job_a")
    assert not push_due("job_a")
    assert push_due("job_b")
    assert push_due("job_a", force=True)
    now[0] += PUSH_EVERY
    assert push_due("job_a")


def test_an_unfinished_checkpoint_never_overwrites_a_finished_one_from_outside_the_lease(monkeypatch):
    """17 Oct 2026: t14's stale copies of nine shards, finished elsewhere, overwrote them on their stop-save."""
    monkeypatch.setattr(box.job, "PUSHED_AT", {})
    api = FakeApi(host="t14")
    api.put_checkpoint_bytes = lambda job, data: api.checkpoints.__setitem__(job, json.loads(data))
    monkeypatch.setattr(box.job, "_REMOTE", api)
    finished = {"records": [1, 2], "finished": True}
    unfinished = json.dumps({"records": [1], "finished": False}).encode()

    api.checkpoints["f66r_1"] = finished
    with pytest.raises(SystemExit) as stop:
        push_checkpoint_bytes("f66r_1", unfinished, force=True)
    assert stop.value.code == TAKEN_ELSEWHERE
    assert api.checkpoints["f66r_1"] == finished

    api.kv["voynich/inflight/f66r_1"] = {"receipt": "r", "host": "vps", "pid": 5}
    with pytest.raises(SystemExit):
        push_checkpoint_bytes("f66r_1", unfinished, force=True)
    assert api.checkpoints["f66r_1"] == finished

    api.kv["voynich/inflight/f66r_1"] = {"receipt": "r", "host": "t14", "pid": os.getpid()}
    push_checkpoint_bytes("f66r_1", unfinished, force=True)
    assert api.checkpoints["f66r_1"] == {"records": [1], "finished": False}

    push_checkpoint_bytes("f66r_2", unfinished, force=True)
    assert api.checkpoints["f66r_2"] == {"records": [1], "finished": False}
    api.checkpoints["f66r_3"] = {"records": [1], "finished": False}
    push_checkpoint_bytes("f66r_3", json.dumps(finished).encode(), force=True)
    assert api.checkpoints["f66r_3"] == finished


def test_lower_topic_job_yields_to_a_waiting_higher_one(data_dir):
    """All slots busy with a sieve shard; a cpu job arrives (higher in the priority): the shard is stopped, its
    message returns once it has saved, and the cpu job takes the slot."""
    api = FakeApi()
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=1, tables=["sito"])
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.round()
    assert r.running["sito_0of120_ofr_c23_m3"].topic == "sito"
    api.add("jadro: --unit letter --lang ofr")
    r.round()
    assert sent == [(1000, queue.signal.SIGTERM)]
    assert r.running["sito_0of120_ofr_c23_m3"].stopping
    assert [line for _, line, _ in api.visible] == ["jadro: --unit letter --lang ofr"]
    r.round()
    assert sent == [(1000, queue.signal.SIGTERM)]
    procs[0][1].returncode = queue.STOPPED
    r.round()
    assert "jadro_letter_ofr" in r.running
    assert [line for _, line, _ in api.visible] == ["sito: --shard 0 --shards 120 --lang ofr --cuts 23"]


def test_topic_of_name_for_adopted_jobs():
    slow = ("teorie_",)
    assert queue.topic_of_name("sito_3of120_ofr_c23-12", slow) == "sito"
    assert queue.topic_of_name("hruba_0of4_latin", slow) == "hruba"
    assert queue.topic_of_name("hruba_2of14_ofr_v2", slow) == "hruba_v2"
    assert queue.topic_of_name("teorie_o2_v13_page_s6_ofr", slow) == "pomalu"
    assert queue.topic_of_name("jadro_letter_ofr", slow) == "cpu"
    assert queue.topic_of_name("teorie_o2_v13_page_s6_ofr", ()) == "cpu"


def test_memory_floor_also_makes_room_for_a_higher_topic(data_dir):
    """A free slot the memory floor keeps empty: a waiting sieve shard still displaces the running cpu job, whose
    1400 MB make room for it."""
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    free = [8000]
    r, procs = runner(api, slots=2, tables=["sito"], free_mb=lambda: free[0], rss=lambda pid: (1400, 1400))
    api.prio = {"topics": ["sito", "cpu"], "pomalu": []}
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.round()
    assert "jadro_letter_ofr" in r.running
    free[0] = 500
    api.add("sito: --shard 1 --shards 120 --lang ofr --cuts 23")
    r.round()
    assert sent == [(1000, queue.signal.SIGTERM)]
    assert r.running["jadro_letter_ofr"].stopping


def test_a_heavy_family_on_top_does_not_starve_a_lighter_one_below(data_dir):
    """Hundreds of 700 MB p2v2 shards in urgent and 1500 free less the 1200 floor: one look at urgent, then the
    p1 shard in test (230 MB, known) runs; urgent is not looked at again this round."""
    api = FakeApi()
    api.prio = {"topics": ["urgent", "test"], "pomalu": []}
    api.kv["voynich/mem/kostra_p2v2"] = {"peak_mb": 700, "samples": 100}
    api.kv["voynich/mem/kostra_p1"] = {"peak_mb": 230, "samples": 100}
    for i in range(10):
        api.visible.append((f"u{i}", f"kostra_p2: --job kostra_p2v2_d_g{i}_A", "urgent"))
    api.visible.append(("t0", "kostra_p1: --job kostra_p1_d_g2_f", "test"))
    r, procs = runner(api, slots=2, tables=["urgent"], free_mb=lambda: 1500)
    r.round()
    assert [j.name for j, _ in procs] == ["kostra_p1_d_g2_f"]
    assert r.mem_skipped == 1 and len(api.visible) == 10 and list(api.in_flight) == ["t0"]


def test_short_jobs_write_their_peak_when_they_end(data_dir):
    """
    Three p2v2 shards measured once each (300 MB) and finished: the family is trusted at 300 MB though far from
    MEM_MIN_SAMPLES; a new machine expects 300 MB of an unseen p2v2 shard, and of another floor's shard the
    default, not the p2v2 peak (no program key: 20 Oct 2026).
    """
    api = FakeApi()
    for i in range(3):
        api.add(f"kostra_p2: --job kostra_p2v2_d_g{i}_A")
    r, procs = runner(api, slots=3, rss=lambda pid: (300, 300))
    r.round()
    r.round()
    for _, proc in procs:
        proc.returncode = 0
    r.round()
    assert api.kv["voynich/mem/kostra_p2v2"]["peak_mb"] == 300 and api.kv["voynich/mem/kostra_p2v2"]["jobs"] == 3
    assert not any(key.startswith("voynich/mem/program/") for key in api.kv)
    other, _ = runner(api, slots=1)
    assert other.need_mb("kostra_p2v2_x_g9_B") == 300
    assert other.need_mb("kostra_p2v3_x_g9_B") == memory.MEM_DEFAULT_MB


def test_heavy_job_on_top_waits_and_a_lighter_one_below_is_taken(data_dir):
    """The cpu job's family peaked at 2000 MB elsewhere (the store); 3000 MB free less the 1200 MB floor leaves
    1800: it goes back into its topic untouched (no ack, no DLQ, no cooldown) and the sieve shard below runs."""
    api = FakeApi()
    api.prio = {"topics": ["cpu", "sito"], "pomalu": []}
    api.kv["voynich/mem/jadro_letter_ofr"] = {"peak_mb": 2000, "samples": 100}
    api.add("jadro: --unit letter --lang ofr")
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=2, tables=["sito"], free_mb=lambda: 3000)
    r.round()
    assert [j.name for j, _ in procs] == ["sito_0of120_ofr_c23_m3"]
    assert [(line, t) for _, line, t in api.visible] == [("jadro: --unit letter --lang ofr", "cpu")]
    assert api.acked == [] and api.dlq == [] and r.failed_at == {}
    assert r.mem_skipped == 1
    r.round()
    assert api.kv["voynich/machine/here"]["mem_skipped"] == 1


def test_nothing_fits_nothing_is_taken_and_the_queue_is_left_alone_for_a_while(data_dir):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    r, procs = runner(api, slots=2, free_mb=lambda: 1500)
    takes = []
    take = api.take_job

    def counted(topic):
        if topic != lamac_api.LATER_TOPIC:
            takes.append(topic)
        return take(topic)

    api.take_job = counted
    r.round()
    assert procs == [] and len(api.visible) == 2 and api.in_flight == {}
    assert r.mem_skipped == 1
    looked = len(takes)
    r.round()
    assert len(takes) == looked and r.mem_skipped == 1


def test_running_jobs_peaks_are_measured_and_shared(data_dir, monkeypatch):
    """The RSS of the running shard is its family's peak, written to the store; a new machine reads it there."""
    api = FakeApi()
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    rss = {1000: (900, 900)}
    r, _ = runner(api, slots=1, tables=["sito"], rss=lambda pid: rss.get(pid))
    r.round()
    r.round()
    assert api.kv["voynich/mem/sito_Nof120_ofr_c23_m3"]["peak_mb"] == 900
    rss[1000] = (1100, 1100)
    r.round()
    assert api.kv["voynich/mem/sito_Nof120_ofr_c23_m3"]["peak_mb"] == 900
    monkeypatch.setattr(queue, "MEM_PUSH_EVERY", 0)
    r.round()
    assert api.kv["voynich/mem/sito_Nof120_ofr_c23_m3"]["peak_mb"] == 1100
    other, _ = runner(api, slots=1, tables=["sito"])
    assert other.need_mb("sito_7of120_ofr_c23_m3") == 1100


def test_the_family_peak_is_the_high_water_mark_not_the_rss_of_the_round(data_dir):
    """A short peak while loading falls between two rounds: VmHWM keeps it, VmRSS is what stopping the job frees."""
    api = FakeApi()
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, _ = runner(api, slots=1, tables=["sito"], rss=lambda pid: (450, 1146))
    r.round()
    r.round()
    assert api.kv["voynich/mem/sito_Nof120_ofr_c23_m3"]["peak_mb"] == 1146
    assert r.rss_now == {"sito_0of120_ofr_c23_m3": 450}
    assert r.running["sito_0of120_ofr_c23_m3"].peak_mb == 1146


def test_what_a_running_job_may_still_grow_is_not_reserved(data_dir):
    """
    Just launched, the shard has not grown to its 1500 MB yet: 3500 free less the 1200 floor is room for a second
    1500 MB shard (RemoteFox 20 Oct 2026: "když to chcípne, tak to chcípne").
    """
    api = FakeApi()
    api.kv["voynich/mem/sito_Nof120_ofr_c23_m3"] = {"peak_mb": 1500, "samples": 100}
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    api.add("sito: --shard 1 --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=2, tables=["sito"], free_mb=lambda: 3500)
    r.round()
    assert [j.name for j, _ in procs] == ["sito_0of120_ofr_c23_m3", "sito_1of120_ofr_c23_m3"]
    assert api.visible == []


def test_an_untrusted_family_counts_its_own_estimate_never_the_programs_peak():
    """
    20 Oct 2026: program/hruba held castilian's 1122 MB (its corpus is 37 MB, latin's 4.4 MB) and every unseen brute
    force family counted it. Now an untrusted family counts its MEM_UNTRUSTED_FAMILY_MB entry or MEM_DEFAULT_MB,
    or more when it has shown more; a trusted one its own peak.
    """
    api = FakeApi()
    api.kv["voynich/mem/program/hruba"] = {"peak_mb": 1122, "samples": 19219, "jobs": 635}
    api.kv["voynich/mem/program/sito"] = {"peak_mb": 1026, "samples": 811, "jobs": 20}
    api.kv["voynich/mem/hruba_Nof20_latin_shbench_open_s2_cap1_prevword_k0"] = {"peak_mb": 155, "samples": 313, "jobs": 8}
    api.kv["voynich/mem/hruba_Nof20_latin_shbench_open_s2_cap1_prevword_k1"] = {"peak_mb": 150, "samples": 5, "jobs": 0}
    api.kv["voynich/mem/hruba_Nof20_castilian_shbench_open_s2_cap1_prevword_k0"] = {"peak_mb": 910, "samples": 26, "jobs": 0}
    api.kv["voynich/mem/sito_Nof15_ofr_c23_m3"] = {"peak_mb": 900, "samples": 100}
    r, _ = runner(api)
    assert r.need_mb("hruba_3of20_latin_shbench_open_s2_cap1_prevword_k0") == 155
    assert r.need_mb("hruba_3of20_latin_shbench_open_s2_cap1_prevword_k1") == memory.MEM_DEFAULT_MB
    assert r.need_mb("hruba_3of20_castilian_shbench_open_s2_cap1_prevword_k0") == 910
    assert r.need_mb("hruba_3of20_mhg_shbench_open_s2_cap1_prevword_k2") == memory.MEM_DEFAULT_MB
    assert r.need_mb("sito_1of15_latin_c23_shs_tee_m3") == memory.MEM_UNTRUSTED_FAMILY_MB["sito_"]
    assert r.need_mb("sito_1of15_ofr_c23_m3") == 900


def test_a_new_wave_inherits_its_relatives_peak_until_it_is_trusted(data_dir):
    """
    30 Oct 2026: every shard of a wave was a family of its own and started at MEM_DEFAULT_MB; the power of 3d held
    up to 2764 MB. A new wave's family (shard starred) now counts the peak of the same role in an earlier wave times
    RELATIVE_MARGIN, read once per program; another role or program is no relative; trusted, its own peak.
    """
    api = FakeApi()
    api.kv["voynich/mem/geo_readback3c_3aq_power_qq_05"] = {"peak_mb": 1909, "samples": 40, "jobs": 1}
    api.kv["voynich/mem/geo_readback3b_3aq_manuscript_real_N"] = {"peak_mb": 684, "samples": 100, "jobs": 3}
    api.kv["voynich/mem/geo_readback2c_2aq_power_qq_N"] = {"peak_mb": 5000, "samples": 100, "jobs": 9}
    r, _ = runner(api)
    assert r.need_mb("geo_readback3d_3aq_power_qq_17") == round(1909 * memory.RELATIVE_MARGIN)
    assert r.need_mb("geo_readback3d_3aq_manuscript_real_02") == round(684 * memory.RELATIVE_MARGIN)
    assert r.need_mb("geo_readback3d_3aq_timm_real_00") == memory.MEM_DEFAULT_MB
    assert api.prefix_reads.count("voynich/mem/geo_readback3") == 1
    api.kv["voynich/mem/geo_readback3d_3aq_power_qq_N"] = {"peak_mb": 2764, "samples": 5, "jobs": 3}
    r.peaks.clear()
    assert r.need_mb("geo_readback3d_3aq_power_qq_17") == 2764


def test_the_vps_takes_castilian_beside_a_skeleton_shard(data_dir):
    """
    The vps of 20 Oct 2026 12:14: 1625 MB free, a p2v2 shard (440 MB family) just launched. The floor of 800 and
    708 MB kept for the shard's growth left no room for a castilian piece of 1122 MB; with the default floor and
    no growth kept it runs.
    """
    api = FakeApi()
    api.prio = {"topics": ["hruba", "cpu"], "pomalu": []}
    api.kv["voynich/mem/kostra_p2v2"] = {"peak_mb": 440, "samples": 114347, "jobs": 859}
    api.kv["voynich/mem/hruba_Nof20_castilian_shbench_open_s2_cap1_prevword_k0"] = {"peak_mb": 1122, "samples": 300, "jobs": 3}
    api.add("kostra_p2: --job kostra_p2v2_k2c23copy3half1rnext_g2-4_B_s8_1of2")
    r, procs = runner(api, slots=2, tables=True, free_mb=lambda: 1625, rss=lambda pid: (20, 20))
    r.mem_floor_mb = queue.MEM_FLOOR_MB
    r.round()
    api.add("hruba: --shard 15 --shards 20 --lang castilian --tag shbench_open_s2_cap1_prevword_k0")
    r.round()
    assert [j.name for j, _ in procs] == ["kostra_p2v2_k2c23copy3half1rnext_g2-4_B_s8_1of2", "hruba_15of20_castilian_shbench_open_s2_cap1_prevword_k0"]


def test_the_default_floor_is_a_small_reserve_for_the_system(monkeypatch):
    monkeypatch.setattr(queue.sys, "argv", ["lamac_queue.py"])
    assert queue.parse_args().mem_floor == queue.MEM_FLOOR_MB == 300
    assert queue.Runner(FakeApi(), 1, "python", []).mem_floor_mb == 300


def test_a_job_killed_again_and_again_ends_in_the_dlq(data_dir):
    """
    SIGKILL unasked (the OOM killer): back into the queue and an hour elsewhere, counted in the store across
    machines; at the KILL_LIMIT-th kill the DLQ takes it instead of the pool.
    """
    api = FakeApi()
    receipt = api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    for kill in range(1, queue.KILL_LIMIT):
        r.failed_at.clear()
        r.round()
        procs[-1][1].returncode = -queue.signal.SIGKILL
        r.round()
        assert api.kv["voynich/killed/jadro_letter_ofr"]["count"] == kill
        assert "jadro_letter_ofr" in r.failed_at and api.dlq == [] and len(api.visible) == 1
    r.failed_at.clear()
    r.round()
    procs[-1][1].returncode = -queue.signal.SIGKILL
    r.round()
    assert len(procs) == queue.KILL_LIMIT
    assert [d["name"] for d in api.dlq] == ["jadro_letter_ofr"] and receipt in api.acked
    assert api.visible == [] and api.inflight() == {} and "voynich/killed/jadro_letter_ofr" not in api.kv


def test_jobs_are_first_in_line_for_the_oom_killer(data_dir, monkeypatch):
    child = subprocess.run([sys.executable, "-c", "print(open('/proc/self/oom_score_adj').read())"], preexec_fn=queue.prefer_for_oom_kill, capture_output=True, text=True, check=True)
    assert child.stdout.strip() == "1000"
    seen = []
    monkeypatch.setattr(queue.subprocess, "Popen", lambda *args, **kwargs: seen.append(kwargs))
    queue.launch(queue.Job(["jadro:", "--unit", "letter", "--lang", "ofr"]), "python")
    assert seen[0]["preexec_fn"] is queue.prefer_for_oom_kill


ENV_PROBE = "import os\nfor name in sorted(os.environ):\n    print(f'{name}={os.environ[name]}')\n"


def test_a_job_runs_with_one_thread_per_math_library(tmp_path, monkeypatch):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "env_probe.py").write_text(ENV_PROBE)
    (tmp_path / "data").mkdir()
    monkeypatch.chdir(tmp_path / "data")
    monkeypatch.setitem(queue.SCRIPTS, "geo_readback2:", "env_probe.py")
    monkeypatch.setenv("OMP_NUM_THREADS", "8")
    proc = queue.launch(queue.Job(["geo_readback2:", "--job", "envprobe"]), sys.executable)
    assert proc.wait(timeout=30) == 0
    seen = dict(line.split("=", 1) for line in Path("pool/lamac_envprobe_run.txt").read_text().splitlines())
    assert {name: seen.get(name) for name in queue.JOB_THREAD_CAPS} == queue.JOB_THREAD_CAPS
    assert seen["PYTHONPATH"] == "../scripts"


def test_parked_messages_are_never_taken_for_memory(data_dir):
    api = FakeApi()
    api.kv["voynich/mem/jadro_letter_ofr"] = {"peak_mb": 5000, "samples": 100}
    api.add("jadro: --unit letter --lang ofr")
    api.visible.append(("p1", "jadro: --unit syllable --lang ofr", lamac_api.SKIPPED_TOPIC))
    later = json.dumps({"line": "jadro: --unit word --lang ofr", "topic": "cpu", "not_before": time.time() + 3600})
    api.visible.append(("p2", later, lamac_api.LATER_TOPIC))
    r, procs = runner(api, slots=2, free_mb=lambda: 3000)
    r.round()
    assert procs == []
    assert sorted(t for _, _, t in api.visible) == ["cpu", lamac_api.SKIPPED_TOPIC]
    assert list(api.in_flight.values()) == [(later, lamac_api.LATER_TOPIC)]


def test_make_room_does_not_stop_a_job_for_one_that_would_not_fit(data_dir):
    """A cpu job of 3000 MB waits above the running sieve shard (500 MB); 2000 free less the floor plus the
    shard's 500 is 1300: the shard goes on."""
    api = FakeApi()
    api.prio = {"topics": ["cpu", "sito"], "pomalu": []}
    api.kv["voynich/mem/jadro_letter_ofr"] = {"peak_mb": 3000, "samples": 100}
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=1, tables=["sito"], free_mb=lambda: 2000, rss=lambda pid: (500, 500))
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.round()
    api.add("jadro: --unit letter --lang ofr")
    r.round()
    r.round()
    assert sent == [] and not r.running["sito_0of120_ofr_c23_m3"].stopping
    assert [line for _, line, _ in api.visible] == ["jadro: --unit letter --lang ofr"]


def test_job_name_of_a_piece_carries_phase_and_seed():
    assert queue.job_name(["teorie:", "--open", "2", "--out", "13", "--state", "page", "--sample", "6", "--lang", "ofr", "--phase", "rukopis:null1", "--seed", "2"]) == "teorie_o2_v13_page_s6_ofr_rukopis-null1_s2"
    assert queue.job_name(["jadro:", "--unit", "letter", "--lang", "ofr", "--phase", "kontrola:states"]) == "jadro_letter_ofr_kontrola-states"
    assert queue.job_name(["jadro:", "--unit", "letter", "--lang", "ofr", "--part", "rukopis"]) == "jadro_letter_ofr_rukopis"


def test_orphan_breaker_processes_get_sigterm_at_start_and_drain(data_dir):
    """A breaker process the runner does not hold (its message went elsewhere) is stopped at start and at drain."""
    api = FakeApi()
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=1, tables=["sito"])
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.processes = lambda: {4242: "sito_7of12_ofr_c23"}
    r.adopt_running()
    assert sent == [(4242, queue.signal.SIGTERM)]
    r.round()
    r.processes = lambda: {4242: "sito_7of12_ofr_c23", 1000: "sito_0of120_ofr_c23_m3"}
    assert r.running["sito_0of120_ofr_c23_m3"].proc.pid == 1000
    sent.clear()
    procs[0][1].returncode = queue.STOPPED
    r.drain()
    assert sorted(sent) == [(1000, queue.signal.SIGTERM), (4242, queue.signal.SIGTERM)]


def test_job_name_tail_is_the_same_in_the_runner_and_in_the_job():
    """The runner names the checkpoint from the command line, the job names its status from its args: one name."""
    import argparse
    for values, args in ((
        {"--part": "kontrola"}, argparse.Namespace(part="kontrola")),
        ({"--phase": "rukopis:null1", "--seed": "2"}, argparse.Namespace(part="rukopis", phase="rukopis:null1", seed=2)),
        ({"--phase": "kontrola:states"}, argparse.Namespace(part="kontrola", phase="kontrola:states", seed=None)),
        ({}, argparse.Namespace(part="all")),
    ):
        assert queue.part_suffix(values) == piece_suffix(args), values
    assert queue.job_name(["teorie:", "--open", "2", "--out", "1", "--state", "page", "--lang", "ofr", "--sample", "6", "--phase", "kontrola:null0", "--seed", "0"]) == "teorie_o2_v1_page_s6_ofr_kontrola-null0_s0"


def test_only_an_unasked_death_or_the_runners_own_stop_cools_a_job_down(data_dir):
    """SIGTERM from outside (drain, deploy) and a process found gone at adoption: back into the queue, taken again
    at once. SIGKILL (the OOM killer): an hour elsewhere."""
    api = FakeApi()
    api.add("jadro: --unit states64 --lang ofr")
    api.add("jadro: --unit states64 --lang latin")
    api.add("jadro: --unit states64 --lang italianmed")
    r, procs = runner(api, slots=3)
    r.round()
    procs[0][1].returncode = -queue.signal.SIGTERM
    procs[1][1].returncode = queue.VANISHED
    procs[2][1].returncode = -queue.signal.SIGKILL
    r.round()
    assert "jadro_states64_ofr" not in r.failed_at
    assert "jadro_states64_latin" not in r.failed_at
    assert "jadro_states64_italianmed" in r.failed_at


def test_a_job_in_cooldown_does_not_block_the_jobs_behind_it(data_dir):
    """15 Oct 2026: after a drain the eight put-back jobs stood at the head of the queue; the runner took the first,
    put it back for its cooldown and ended the round, every round, so the machine idled for an hour. The cooled
    messages are held until the round is over, so the take behind them gets the next job."""
    api = FakeApi()
    api.add("teorie: --open 2 --out 1 --state page --lang ofr --sample 6 --phase kontrola:null0 --seed 1")
    api.add("teorie: --open 2 --out 1 --state page --lang ofr --sample 6 --phase kontrola:null0 --seed 2")
    r, procs = runner(api, slots=1)
    r.failed_at["teorie_o2_v1_page_s6_ofr_kontrola-null0_s1"] = time.time()
    r.round()
    assert [job.name for job, _ in procs] == ["teorie_o2_v1_page_s6_ofr_kontrola-null0_s2"]
    assert [line.split("--seed ")[1] for _, line, _ in api.visible] == ["1"]


@pytest.mark.parametrize("signum", [queue.signal.SIGTERM, queue.signal.SIGUSR1])
def test_sigterm_from_systemctl_stop_drains_like_sigusr1(data_dir, monkeypatch, signum):
    """`systemctl stop` sends SIGTERM to the runner: it must drain (jobs save, messages go back), not die."""
    import argparse
    drained = []
    previous = {s: queue.signal.getsignal(s) for s in (queue.signal.SIGTERM, queue.signal.SIGUSR1)}
    args = argparse.Namespace(drain=False, slots=1, all_cores=True, mem_floor=0, python="python3")
    monkeypatch.setattr(queue, "parse_args", lambda: args)
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(FakeApi))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(Runner, "adopt_running", lambda self: None)
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(queue, "stop_orphans", lambda *a, **k: [])
    monkeypatch.setattr(Runner, "round", lambda self: os.kill(os.getpid(), signum))
    monkeypatch.setattr(Runner, "drain", lambda self: drained.append(True))
    try:
        queue.main()
    finally:
        for s, handler in previous.items():
            queue.signal.signal(s, handler)
    assert drained == [True]


def test_pause_stops_the_jobs_takes_none_and_resume_takes_again(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 0)
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    r, procs = runner(api, slots=2)
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.processes = dict
    r.round()
    procs[0][1].returncode = queue.STOPPED
    api.send_command("here", "pause")
    assert r.obey() is None
    assert r.paused and api.is_paused() and r.running == {}
    assert (1000, queue.signal.SIGTERM) in sent and (1001, queue.signal.SIGKILL) in sent
    assert len(api.visible) == 2 and api.inflight() == {} and r.failed_at == {}
    assert api.kv["voynich/command_ack/here"]["text"].startswith("paused: 2 jobs stopped")
    r.round()
    r.round()
    assert len(procs) == 2 and api.kv["voynich/machine/here"]["state"] == "paused"
    api.send_command("here", "pause")
    r.obey()
    assert api.kv["voynich/command_ack/here"]["text"] == "already paused"
    api.send_command("here", "resume")
    assert r.obey() is None
    assert not r.paused and not api.is_paused()
    r.round()
    assert len(procs) == 4 and api.kv["voynich/machine/here"]["state"] == "running"


def test_a_restarted_runner_stays_paused(data_dir, monkeypatch):
    """The flag lives in the store, so a re-exec (restart, deploy) comes back paused."""
    import argparse
    seen = []
    previous = queue.signal.getsignal(queue.signal.SIGTERM)
    api = FakeApi()
    api.set_paused(True)
    monkeypatch.setattr(queue, "parse_args", lambda: argparse.Namespace(drain=False, slots=1, all_cores=True, mem_floor=0, python="python3"))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(Runner, "adopt_running", lambda self: None)
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(queue, "stop_orphans", lambda *a, **k: [])
    monkeypatch.setattr(Runner, "round", lambda self: (seen.append(self.paused), os.kill(os.getpid(), queue.signal.SIGTERM)))
    monkeypatch.setattr(Runner, "drain", lambda self: None)
    try:
        queue.main()
    finally:
        queue.signal.signal(queue.signal.SIGTERM, previous)
    assert seen == [True]


@pytest.mark.parametrize("reexec", [True, False])
def test_a_drained_runner_started_again_takes_no_job(data_dir, monkeypatch, reexec):
    """
    5 Nov 2026, t14: drained at 9:19, started again at 13:08 and took eleven jobs on the cap and slots in the store.
    The order leaves the pause flag, so the next runner, re-executed or started by systemd, idles until resume.
    """
    import argparse
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 0)
    monkeypatch.setattr(queue.os, "cpu_count", lambda: 14)
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.set_runner_setting("cores", "all")
    api.set_runner_setting("slots", 11)
    drained, _ = runner(api, slots=1)
    drained.kill, drained.processes = (lambda pid, sig: None), dict
    drained.round()
    api.send_command("here", "drain")
    assert drained.obey() == "exit" and api.kv["voynich/paused/here"]["by"] == "drain"
    api.add("jadro: --unit syllable --lang ofr")

    launched, rounds = [], []
    real_round = Runner.round

    def one_round_then_stop(self):
        real_round(self)
        rounds.append(self.slots)
        os.kill(os.getpid(), queue.signal.SIGTERM)

    previous = {s: queue.signal.getsignal(s) for s in (queue.signal.SIGTERM, queue.signal.SIGUSR1)}
    if reexec:
        monkeypatch.setenv(queue.REEXEC_ENV, "1")
    monkeypatch.setattr(queue, "parse_args", lambda: argparse.Namespace(drain=False, slots=14, all_cores=True, mem_floor=0, python="python3"))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(queue, "launch", lambda job, python: launched.append(job.name) or FakeProc(2000))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(queue, "catch_up_code", lambda api, scripts: None)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(queue, "stop_orphans", lambda *a, **k: [])
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(Runner, "start_pressure_watch", lambda self: None)
    monkeypatch.setattr(Runner, "round", one_round_then_stop)
    try:
        queue.main()
    finally:
        for s, handler in previous.items():
            queue.signal.signal(s, handler)
    assert rounds == [11] and launched == []
    assert api.kv["voynich/machine/here"]["state"] == "paused" and api.kv["voynich/paused/here"]["by"] == "drain"
    assert len(api.visible) == 2


def test_a_start_without_the_store_waits_for_it_and_says_so_once(monkeypatch):
    """5 Nov 2026, t14 booted without network: the start re-executed every round with a traceback."""
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    api = FakeApi()
    api.set_paused(True, by="drain")
    failures = [OSError("Name or service not known"), urllib.error.URLError("down")]
    answer = api.is_paused

    def flaky() -> bool:
        if failures:
            raise failures.pop(0)
        return answer()

    api.is_paused = flaky
    queue.LOG_TAIL.clear()
    assert queue.wait_for_pause_flag(api, []) is True
    assert sum("does not answer at start" in line for line in queue.LOG_TAIL) == 1
    assert sum("the store answers, starting" in line for line in queue.LOG_TAIL) == 1
    failures[:] = [OSError("down")] * 3
    assert queue.wait_for_pause_flag(api, [queue.signal.SIGTERM]) is None


def test_skipped_jobs_are_parked_and_released_when_the_skip_list_changes(data_dir):
    api = FakeApi()
    api.add("hruba: --shard 0 --shards 4 --lang latin")
    api.add("hruba: --shard 1 --shards 4 --lang latin")
    api.add("hruba: --shard 0 --shards 4 --lang ofr")
    api.prio = {"topics": ["hruba", "cpu"], "pomalu": [], "skip": ["hruba_0of4", "teorie_"]}
    r, procs = runner(api, slots=2, tables=True)
    r.round()
    assert [j.name for j, _ in procs] == ["hruba_1of4_latin"]
    assert sorted(line for _, line, t in api.visible if t == lamac_api.SKIPPED_TOPIC) == ["hruba: --shard 0 --shards 4 --lang latin", "hruba: --shard 0 --shards 4 --lang ofr"]
    r.round()
    assert len(procs) == 1
    assert lamac_api.release_skipped(api, ["hruba_0of4_ofr"]) == (1, 1)
    assert [line for _, line, t in api.visible if t == "hruba"] == ["hruba: --shard 0 --shards 4 --lang latin"]
    assert lamac_api.release_skipped(api, []) == (1, 0)
    assert all(t == "hruba" for _, _, t in api.visible)


def test_a_skipped_job_does_not_make_room(data_dir):
    api = FakeApi()
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, _ = runner(api, slots=1, tables=["sito"])
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.round()
    api.prio = {"topics": ["cpu", "sito"], "pomalu": [], "skip": ["jadro_"]}
    api.add("jadro: --unit letter --lang ofr")
    r.round()
    assert sent == [] and [t for _, _, t in api.visible] == [lamac_api.SKIPPED_TOPIC]


def test_priority_keeps_what_is_not_given(monkeypatch, capsys):
    stored = {}

    class Store:
        def priority(self):
            return {"pomalu": [], "skip": [], **stored.get("p", {"topics": ["cpu"]})}

        def set_priority(self, topics, pomalu, skip):
            stored["p"] = {"topics": topics, "pomalu": pomalu, "skip": skip}

        def take_all(self, topic):
            return []

    monkeypatch.setattr(lamac_api.Api, "from_config", staticmethod(Store))
    for argv in (["sito", "cpu", "--slow", "teorie_"], ["--skip", "hruba_"], ["cpu", "sito"], ["--skip"], []):
        monkeypatch.setattr(lamac_api.sys, "argv", ["lamac_api.py", "priority", *argv])
        lamac_api.main()
        if argv == ["--skip", "hruba_"]:
            assert stored["p"] == {"topics": ["sito", "cpu"], "pomalu": ["teorie_"], "skip": ["hruba_"]}
    assert stored["p"] == {"topics": ["cpu", "sito"], "pomalu": ["teorie_"], "skip": []}
    assert "skipped (never taken): none" in capsys.readouterr().out


def make_tree(root: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return root


def tree_snapshot(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def bundle_api(tmp_path: Path, files: dict[str, str], version: str = "v1") -> FakeApi:
    source = make_tree(tmp_path / "source", files)
    tarball, manifest = lamac_api.build_bundle(source, version)
    api = FakeApi()
    api.kv[f"voynich/code/{version}"] = tarball
    api.kv[f"voynich/code/{version}/manifest"] = manifest
    return api


def test_build_bundle_carries_the_top_level_scripts_only(tmp_path):
    source = make_tree(tmp_path / "s", {"a.py": "A", "b.py": "B", "a.sync-conflict-20261015-1.py": "X", "notes.md": "n", "sub/c.py": "C"})
    tarball, manifest = lamac_api.build_bundle(source, "v9")
    assert manifest["version"] == "v9" and sorted(manifest["sha256"]) == ["a.py", "b.py"]
    assert {name: data for name, (data, _) in queue.unpack_bundle(tarball).items()} == {"a.py": b"A", "b.py": b"B"}


def test_deploy_installs_the_bundle_and_keeps_the_rest_of_the_tree(tmp_path):
    api = bundle_api(tmp_path, {"lamac.py": "new lamac", "lamac_queue.py": "new runner"})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac", "gone.py": "old", "INDEX.md": "doc", "glyphs/hmm.py": "g", "__pycache__/x.pyc": "c"})
    text = queue.install_bundle(api, "v1", scripts)
    assert text == "deployed v1: 2 scripts verified, tree swapped"
    assert tree_snapshot(scripts) == {"INDEX.md": b"doc", "glyphs/hmm.py": b"g", "lamac.py": b"new lamac", "lamac_queue.py": b"new runner"}
    assert sorted(p.name for p in scripts.parent.iterdir()) == ["scripts", "scripts.deployed.json"]


def test_deploy_leaves_a_tree_already_in_place_alone(tmp_path):
    api = bundle_api(tmp_path, {"lamac.py": "same"})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "same", "__pycache__/x.pyc": "c"})
    assert queue.install_bundle(api, "v1", scripts) == "deployed v1: all 1 scripts were already in place"
    assert (scripts / "__pycache__" / "x.pyc").exists()


def test_the_runner_knows_the_release_it_installed_and_a_tree_edited_after_it(tmp_path, monkeypatch):
    source = make_tree(tmp_path / "source", {"lamac.py": "new lamac"})
    tarball, manifest = lamac_api.build_bundle(source, "20261017T131019Z-19d42905", 37)
    api = FakeApi()
    api.kv["voynich/code/20261017T131019Z-19d42905"] = tarball
    api.kv["voynich/code/20261017T131019Z-19d42905/manifest"] = manifest
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac"})
    monkeypatch.setattr(queue, "git_revision", lambda path: "5d3e01a+dirty")
    assert queue.running_version(scripts) == ("5d3e01a+dirty", None)
    queue.install_bundle(api, "20261017T131019Z-19d42905", scripts)
    assert queue.running_version(scripts) == ("20261017T131019Z-19d42905", "v37")
    (scripts / "lamac.py").write_text("edited in the synced tree")
    assert queue.running_version(scripts) == ("5d3e01a+dirty", "v37+dirty")
    monkeypatch.setattr(queue, "git_revision", lambda path: None)
    assert queue.running_version(scripts) == ("unknown", "v37+dirty")


def test_a_tree_already_in_place_records_the_release_too(tmp_path):
    source = make_tree(tmp_path / "source", {"lamac.py": "same"})
    tarball, manifest = lamac_api.build_bundle(source, "v-long", 4)
    api = FakeApi(kv={"voynich/code/v-long": tarball, "voynich/code/v-long/manifest": manifest})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "same"})
    queue.install_bundle(api, "v-long", scripts)
    assert queue.running_version(scripts) == ("v-long", "v4")


def test_the_machine_beat_carries_the_code_it_runs(data_dir):
    api = FakeApi()
    r, procs = runner(api)
    r.version, r.release = "20261017T131019Z-19d42905", "v37"
    r.round()
    beat = api.kv["voynich/machine/here"]
    assert beat["version"] == "20261017T131019Z-19d42905" and beat["release"] == "v37"


def test_a_corrupted_bundle_leaves_the_old_tree_intact(tmp_path):
    api = bundle_api(tmp_path, {"lamac.py": "new lamac", "lamac_queue.py": "new runner"})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac", "INDEX.md": "doc"})
    before = tree_snapshot(scripts)
    good = api.kv["voynich/code/v1"]
    forged, _ = lamac_api.build_bundle(make_tree(tmp_path / "forged", {"lamac.py": "evil lamac", "lamac_queue.py": "new runner"}), "v1")
    api.kv["voynich/code/v1"] = forged
    with pytest.raises(ValueError, match="lamac.py differs"):
        queue.install_bundle(api, "v1", scripts)
    api.kv["voynich/code/v1"] = good[: len(good) // 2]
    with pytest.raises((EOFError, OSError, queue.tarfile.TarError, queue.zlib.error)):
        queue.install_bundle(api, "v1", scripts)
    with pytest.raises(ValueError, match="not in the store"):
        queue.install_bundle(api, "v2", scripts)
    assert tree_snapshot(scripts) == before
    assert sorted(p.name for p in scripts.parent.iterdir()) == ["scripts"]


def test_a_mismatch_after_the_swap_puts_the_old_tree_back(tmp_path, monkeypatch):
    api = bundle_api(tmp_path, {"lamac.py": "new lamac"})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac"})
    real = queue.installed_hashes
    monkeypatch.setattr(queue, "installed_hashes", lambda path: {"lamac.py": "bad"} if path == scripts and (path / "lamac.py").read_text() == "new lamac" else real(path))
    with pytest.raises(ValueError, match="the installed tree"):
        queue.install_bundle(api, "v1", scripts)
    assert tree_snapshot(scripts) == {"lamac.py": b"old lamac"}
    assert sorted(p.name for p in scripts.parent.iterdir()) == ["scripts"]


def test_deploy_order_answers_and_asks_for_an_exec(data_dir, tmp_path, monkeypatch):
    api = bundle_api(tmp_path, {"lamac.py": "new lamac"})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac"})
    monkeypatch.setattr(queue, "CODE_DIR", scripts)
    r, _ = runner(api)
    api.send_command("here", "deploy", "nope")
    assert r.obey() is None
    assert api.kv["voynich/command_ack/here"]["text"].startswith("deploy failed: ValueError: bundle nope")
    api.send_command("here", "deploy", "v1")
    assert r.obey() == "exec"
    assert api.kv["voynich/command_ack/here"]["text"].startswith("deployed v1: 1 scripts verified")
    assert (scripts / "lamac.py").read_text() == "new lamac"


def test_a_short_job_beats_at_launch_and_its_beat_goes_when_it_ends(data_dir):
    """A job shorter than HEARTBEAT_EVERY (skeleton shards, ~49 s) is seen by the overview from its launch."""
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.beating = True
    r.round()
    assert api.heartbeat("jadro_letter_ofr") is not None and "jadro_letter_ofr" in api.inflight()
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    procs[0][1].returncode = 0
    r.round()
    assert api.heartbeats() == {} and api.inflight() == {} and api.acked == ["r0"]


def test_the_in_flight_record_carries_the_first_heartbeat(monkeypatch):
    puts = []
    monkeypatch.setattr(lamac_api.Api, "kv_put", lambda self, key, value, ttl=None: puts.append((key, value)))
    api = Recorded({})
    object.__setattr__(api, "host", "here")
    api.mark_inflight("j", "r", 1, "t", "jadro: --unit letter --lang ofr", "test")
    assert [key for key, _ in puts] == ["voynich/inflight/j", "voynich/heartbeat/j"]
    assert puts[0][1]["line"] == "jadro: --unit letter --lang ofr" and puts[0][1]["topic"] == "test"


class Execed(BaseException):
    """os.execv never returns: a BaseException, so the runner's catch-all for a failed round does not swallow it."""


def start_runner(api: FakeApi, scripts: Path, monkeypatch, reexec: bool = False) -> tuple[list, list]:
    """main() up to its first round, the re-exec recorded (with the mark it sets) instead of done."""
    import argparse
    execs, rounds = [], []
    previous = queue.signal.getsignal(queue.signal.SIGTERM)
    monkeypatch.setenv(queue.REEXEC_ENV, "1")
    if not reexec:
        monkeypatch.delenv(queue.REEXEC_ENV)
    monkeypatch.setattr(queue, "CODE_DIR", scripts)
    monkeypatch.setattr(queue, "parse_args", lambda: argparse.Namespace(drain=False, slots=1, all_cores=True, mem_floor=0, python="python3"))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(Runner, "adopt_running", lambda self: None)
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(Runner, "round", lambda self: (rounds.append(True), os.kill(os.getpid(), queue.signal.SIGTERM)))
    monkeypatch.setattr(Runner, "drain", lambda self: None)

    def fake_execv(path, argv):
        execs.append(os.environ.get(queue.REEXEC_ENV))
        raise Execed

    monkeypatch.setattr(queue.os, "execv", fake_execv)
    try:
        queue.main()
    except Execed:
        pass
    finally:
        queue.signal.signal(queue.signal.SIGTERM, previous)
    return execs, rounds


def current_bundle(tmp_path: Path, recorded: str | None) -> tuple[FakeApi, Path]:
    api = bundle_api(tmp_path, {"lamac.py": "new lamac"}, version="v2")
    api.kv["voynich/code/current"] = "v2"
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac"})
    if recorded is not None:
        queue.record_deployed(scripts, {"version": recorded, "seq": 1, "sha256": queue.installed_hashes(scripts)})
    return api, scripts


@pytest.mark.parametrize("recorded", ["v1", None])
def test_a_fresh_start_on_old_code_installs_current_and_re_executes(data_dir, tmp_path, monkeypatch, recorded):
    """Only the last order waits for a machine: one offline across deploys catches up at its start (bherzet, 17 Oct 2026)."""
    api, scripts = current_bundle(tmp_path, recorded)
    execs, rounds = start_runner(api, scripts, monkeypatch)
    assert execs == ["1"] and rounds == []
    assert (scripts / "lamac.py").read_text() == "new lamac"
    assert json.loads(queue.deployed_record(scripts).read_text())["version"] == "v2"


def test_a_fresh_start_on_current_code_does_nothing(data_dir, tmp_path, monkeypatch):
    api, scripts = current_bundle(tmp_path, "v2")
    execs, rounds = start_runner(api, scripts, monkeypatch)
    assert execs == [] and rounds == [True] and api.current_asked == 1
    assert (scripts / "lamac.py").read_text() == "old lamac"


def test_a_re_executed_runner_does_not_check_again(data_dir, tmp_path, monkeypatch):
    api, scripts = current_bundle(tmp_path, "v1")
    execs, rounds = start_runner(api, scripts, monkeypatch, reexec=True)
    assert execs == [] and rounds == [True] and api.current_asked == 0
    assert queue.REEXEC_ENV not in os.environ


def test_a_git_working_tree_is_not_swapped_at_start(data_dir, tmp_path, monkeypatch):
    api, scripts = current_bundle(tmp_path, None)
    (scripts.parent / ".git").mkdir()
    execs, rounds = start_runner(api, scripts, monkeypatch)
    assert execs == [] and rounds == [True] and api.current_asked == 0
    assert (scripts / "lamac.py").read_text() == "old lamac"


def test_a_store_that_does_not_answer_at_start_leaves_the_old_code_running(data_dir, tmp_path, monkeypatch):
    api, scripts = current_bundle(tmp_path, "v1")
    api.current_error = urllib.error.URLError("down")
    execs, rounds = start_runner(api, scripts, monkeypatch)
    assert execs == [] and rounds == [True]
    assert (scripts / "lamac.py").read_text() == "old lamac"
    assert any("code check at start failed, running the code on disk: URLError" in line for line in queue.LOG_TAIL)


def test_a_deploy_order_re_executes_with_the_mark(data_dir, tmp_path, monkeypatch):
    api, scripts = current_bundle(tmp_path, "v2")
    api.send_command("here", "deploy", "v2")
    monkeypatch.setattr(queue, "install_bundle", lambda api, version, scripts: f"deployed {version}")
    execs, rounds = start_runner(api, scripts, monkeypatch)
    assert execs == ["1"] and rounds == []


def checking_runner(tmp_path: Path, monkeypatch, recorded: str) -> tuple[Runner, FakeApi, Path, list[float]]:
    """A runner built at time 1000 on a tree recorded as `recorded`, the store's current bundle v2, the clock in the list."""
    clock = [1000.0]
    monkeypatch.setattr(queue.time, "time", lambda: clock[0])
    api, scripts = current_bundle(tmp_path, recorded)
    monkeypatch.setattr(queue, "CODE_DIR", scripts)
    r, _ = runner(api)
    return r, api, scripts, clock


def test_a_living_runner_checks_the_code_at_most_once_an_hour(data_dir, tmp_path, monkeypatch):
    r, api, scripts, clock = checking_runner(tmp_path, monkeypatch, "v2")
    clock[0] += queue.CODE_CHECK_EVERY - 1
    assert r.check_code() is None and api.current_asked == 0
    clock[0] += 1
    assert r.check_code() is None and api.current_asked == 1
    clock[0] += queue.CODE_CHECK_EVERY - 1
    assert r.check_code() is None and api.current_asked == 1
    assert (scripts / "lamac.py").read_text() == "old lamac"


def test_the_first_round_after_a_long_suspend_installs_the_new_code(data_dir, tmp_path, monkeypatch):
    r, api, scripts, clock = checking_runner(tmp_path, monkeypatch, "v1")
    clock[0] += 5 * queue.CODE_CHECK_EVERY
    assert r.check_code() == "exec" and api.current_asked == 1
    assert (scripts / "lamac.py").read_text() == "new lamac"
    assert json.loads(queue.deployed_record(scripts).read_text())["version"] == "v2"
    assert r.check_code() is None and api.current_asked == 1


def test_a_store_that_does_not_answer_the_hourly_check_is_said_once(data_dir, tmp_path, monkeypatch):
    r, api, scripts, clock = checking_runner(tmp_path, monkeypatch, "v1")
    api.current_error = urllib.error.URLError("down")
    queue.LOG_TAIL.clear()
    for _ in range(2):
        clock[0] += queue.CODE_CHECK_EVERY
        assert r.check_code() is None
    assert api.current_asked == 2 and (scripts / "lamac.py").read_text() == "old lamac"
    assert sum("code check: failed, running the code on disk" in line for line in queue.LOG_TAIL) == 1


@pytest.mark.parametrize("paused", [False, True])
def test_a_runner_that_slept_through_a_deploy_installs_it_before_the_later_drain(data_dir, tmp_path, monkeypatch, paused):
    """The drain that replaced the deploy's order waits for the re-executed runner, a pause stays in the store."""
    api, scripts = current_bundle(tmp_path, "v1")
    api.send_command("here", "drain")
    api.set_paused(paused)
    monkeypatch.setattr(queue, "CODE_CHECK_EVERY", 0)
    execs, rounds = start_runner(api, scripts, monkeypatch, reexec=True)
    assert execs == ["1"] and rounds == []
    assert (scripts / "lamac.py").read_text() == "new lamac"
    assert api.command()["command"] == "drain" and api.is_paused() == paused


def test_job_messages_carry_the_48_hour_timeout():
    sent = []

    class Wire(lamac_api.Api):
        def call(self, method, path, body=None, content_type="application/json"):
            sent.append(body)
            return {"receipts": [f"r{i}" for i in range(len(body))]}

        def ack(self, receipt):
            return True

    api = Wire("http://x", "b", "t", "here")
    api.add_jobs(["jadro: --unit letter --lang ofr", "hruba: --shard 0 --shards 4 --lang ofr"])
    api.requeue_as("r0", "teorie: --open 2 --out 13 --lang ofr", "pomalu")
    assert [m["timeout"] for body in sent for m in body] == [172800, 172800, 172800]


def test_the_runner_log_tail_goes_to_the_store_once_a_minute(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "LOG_TAIL", queue.deque(maxlen=3))
    api = FakeApi()
    r, _ = runner(api, slots=0)
    for i in range(5):
        queue.log(f"line {i}")
    r.round()
    assert [line.split(" ", 1)[1] for line in api.kv["voynich/log/here"].splitlines()] == ["line 2", "line 3", "line 4"]
    queue.log("line 5")
    r.round()
    assert "line 5" not in api.kv["voynich/log/here"]
    r.log_sent_at = 0
    r.round()
    assert api.kv["voynich/log/here"].endswith("line 5")


def test_the_inflight_record_is_the_lease_whoever_started_first():
    class Store(lamac_api.Api):
        def __init__(self, kv):
            super().__init__("http://x", "b", "t", "notebook")
            self.kv = kv

        def kv_get(self, key):
            return self.kv.get(key)

    taken_over = {"voynich/inflight/sito_1": {"receipt": "r", "host": "vps", "pid": 5, "started": "2026-10-15T20:00"}, "voynich/heartbeat/sito_1": 1.0}
    assert Store(taken_over).held_by_me("sito_1", "2026-10-15T08:00") == ("vps", "5", "2026-10-15T20:00")
    assert Store(taken_over).held_by_me("sito_1", "2026-10-15T21:00") == ("vps", "5", "2026-10-15T20:00")
    no_beat = {"voynich/inflight/sito_1": {"receipt": "r", "host": "vps", "pid": 5, "started": "2026-10-15T20:00"}}
    assert Store(no_beat).held_by_me("sito_1", "2026-10-15T08:00") is None
    mine = {"voynich/inflight/sito_1": {"receipt": "r", "host": "notebook", "pid": os.getpid(), "started": "x"}, "voynich/heartbeat/sito_1": 1.0}
    assert Store(mine).held_by_me("sito_1", "x") is None


def test_send_command_checks_the_argument():
    class Store(lamac_api.Api):
        def kv_put(self, key, value, ttl=None):
            pass

    api = Store("http://x", "b", "t", "here")
    assert api.send_command("vps", "deploy", "v1")["version"] == "v1"
    assert lamac_api.describe_order(api.send_command("vps", "stop", "job_a")) == "stop job_a"
    with pytest.raises(ValueError):
        api.send_command("vps", "deploy")
    with pytest.raises(ValueError):
        api.send_command("vps", "pause", "x")
    assert api.send_command("vps", "nice", "19")["value"] == 19
    assert lamac_api.describe_order(api.send_command("vps", "nice", "0")) == "nice 0"
    assert lamac_api.describe_order(api.send_command("vps", "slots", "2")) == "slots 2"
    assert api.send_command("vps", "slots", "all")["value"] == "all"
    assert lamac_api.describe_order(api.send_command("vps", "slots", "spare")) == "slots spare"
    for command, argument in (("nice", "20"), ("nice", "-1"), ("slots", "0"), ("slots", "two"), ("nice", None)):
        with pytest.raises(ValueError):
            api.send_command("vps", command, argument)


def test_command_all_writes_the_order_for_every_host(monkeypatch, capsys):
    sent = []

    class Store:
        def kv_get(self, key):
            return ["kamos1"] if key == "voynich/hosts" else None

        def send_command(self, host, command, argument=None):
            sent.append((host, command))
            return {"id": f"{host}-1", "command": command}

    monkeypatch.setattr(lamac_api.Api, "from_config", staticmethod(Store))
    monkeypatch.setattr(lamac_api.sys, "argv", ["lamac_api.py", "command", "all", "pause"])
    lamac_api.main()
    from pool.lamac_api_setup import HOSTS
    assert sent == [(host, "pause") for host in (*HOSTS, "kamos1")]


def take_over(api: FakeApi, name: str) -> None:
    """Another machine now holds the job: the message timed out here, was taken there under the same receipt."""
    record = api.kv[f"voynich/inflight/{name}"]
    api.kv[f"voynich/inflight/{name}"] = {**record, "host": "elsewhere", "pid": 77}


def test_a_finished_job_taken_over_by_another_host_is_not_acked(data_dir, capsys):
    api = FakeApi()
    receipt = api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    take_over(api, "jadro_letter_ofr")
    (data_dir / "checkpoints" / "jadro_letter_ofr.json").write_text(json.dumps({"finished": True}))
    procs[0][1].returncode = 0
    r.round()
    assert api.acked == [] and api.results == [] and receipt in api.in_flight
    assert api.inflight()["jadro_letter_ofr"]["host"] == "elsewhere" and "jadro_letter_ofr" not in r.running
    assert "no longer mine (now elsewhere PID 77), leaving the message alone" in capsys.readouterr().out


def test_a_killed_job_whose_record_is_gone_is_not_put_back(data_dir):
    api = FakeApi()
    receipt = api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    del api.kv["voynich/inflight/jadro_letter_ofr"]
    procs[0][1].returncode = -queue.signal.SIGKILL
    r.settle_ended()
    assert api.visible == [] and receipt in api.in_flight and r.running == {}


def test_drain_leaves_a_taken_over_job_alone(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 0)
    monkeypatch.setattr(queue.os, "kill", lambda pid, sig: None)
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    r, _ = runner(api, slots=2)
    r.round()
    take_over(api, "jadro_syllable_ofr")
    r.drain()
    assert r.running == {} and [line for _, line, _ in api.visible] == ["jadro: --unit letter --lang ofr"]
    assert list(api.inflight()) == ["jadro_syllable_ofr"]


def test_reaper_leaves_a_record_another_host_took_since_the_sweep(data_dir):
    api = FakeApi()
    receipt = api.add("teorie: --open 2 --out 13 --lang ofr")
    api.take_job("cpu")
    api.kv["voynich/inflight/teorie_o2_v13_page_ofr"] = {"receipt": receipt, "host": "fresh", "pid": 5, "started": "y"}
    r, _ = runner(api, slots=0)
    r.reap_dead({"teorie_o2_v13_page_ofr": {"receipt": receipt, "host": "deadhost", "pid": 1, "started": "x"}})
    assert api.visible == [] and api.inflight()["teorie_o2_v13_page_ofr"]["host"] == "fresh"


@pytest.mark.parametrize("finished", [True, False])
def test_a_copy_whose_record_names_another_receipt_is_acked(data_dir, finished, capsys):
    """Two messages of one job: the copy taken elsewhere wrote the record over ours. Ours is acked (finished or not), the other message and its record stay."""
    api = FakeApi()
    mine = api.add("jadro: --unit letter --lang ofr")
    other = api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    api.take_job("cpu")
    api.kv["voynich/inflight/jadro_letter_ofr"] = {**api.kv["voynich/inflight/jadro_letter_ofr"], "receipt": other, "host": "elsewhere", "pid": 77}
    if finished:
        api.checkpoints["jadro_letter_ofr"] = {"finished": True}
    procs[0][1].returncode = 0 if finished else queue.TAKEN_ELSEWHERE
    r.round()
    assert api.acked == [mine] and other in api.in_flight and api.visible == [] and api.results == []
    assert api.inflight()["jadro_letter_ofr"]["receipt"] == other and r.running == {}
    assert f"jadro_letter_ofr: a copy, elsewhere holds the job under another message ({other}); ours ({mine}) acked" in capsys.readouterr().out


def test_a_lease_taken_over_under_the_same_receipt_is_left_alone(data_dir):
    api = FakeApi()
    receipt = api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    take_over(api, "jadro_letter_ofr")
    procs[0][1].returncode = queue.TAKEN_ELSEWHERE
    r.round()
    assert api.acked == [] and receipt in api.in_flight and api.visible == []


def test_drain_acks_a_killed_copy_whose_record_names_another_receipt(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 0)
    api = FakeApi()
    mine = api.add("jadro: --unit letter --lang ofr")
    other = api.add("jadro: --unit letter --lang ofr")
    r, _ = runner(api, slots=1)
    r.kill, r.processes = (lambda pid, sig: None), (lambda: {})
    r.round()
    api.take_job("cpu")
    api.kv["voynich/inflight/jadro_letter_ofr"] = {**api.kv["voynich/inflight/jadro_letter_ofr"], "receipt": other, "host": "elsewhere", "pid": 77}
    r.drain()
    assert api.acked == [mine] and other in api.in_flight and api.visible == []


@pytest.mark.parametrize("how", ["order", "signal"])
def test_a_drain_sends_the_log_tail_before_the_runner_ends(data_dir, monkeypatch, how):
    """Without it `logs` showed the tail of the last minute's send, never the drain."""
    api = FakeApi()
    r, _ = runner(api)
    r.kill, r.processes = (lambda pid, sig: None), (lambda: {})
    monkeypatch.setattr(queue, "running_version", lambda scripts: ("v", None))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(Runner, "start_pressure_watch", lambda self: None)
    monkeypatch.setattr(queue.signal, "signal", lambda signum, handler: handler(signum, None) if how == "signal" and signum == queue.signal.SIGTERM else None)
    if how == "order":
        api.send_command("here", "drain")
    queue.serve(r, type("Args", (), {"slots": 2, "mem_floor": 1200})())
    sent = api.runner_log("here")
    assert sent is not None and "leaving the pool" in sent and sent.endswith("left the pool")
    assert api.is_paused() == (how == "order")


class Recorded(lamac_api.Api):
    """An Api whose requests are answered from `answers` by path and recorded."""

    def __init__(self, answers: dict[str, bytes]):
        object.__setattr__(self, "answers", answers)
        object.__setattr__(self, "asked", [])

    def request(self, method, path, body=None, content_type="application/json", retry=None):
        self.asked.append(f"{method} {path}")
        return self.answers[path]


def test_kv_values_is_one_request_and_gives_bytes_back_but_never_for_checkpoints():
    blob = gzip.compress(b"bundle")
    answer = {
        "voynich/code/a": {"base64": lamac_api.base64.b64encode(blob).decode(), "content_type": "application/gzip"},
        "voynich/code/b": {"base64": "AAE=", "content_type": "application/octet-stream"},
    }
    api = Recorded({"/kv/?prefix=voynich%2Fcode%2F&values=1": json.dumps(answer).encode()})
    assert api.kv_values_by_name("voynich/code/") == {"a": blob, "b": b"\x00\x01"}
    assert api.asked == ["GET /kv/?prefix=voynich%2Fcode%2F&values=1"]
    for prefix in ("voynich/checkpoint/", "voynich/checkpoint/f66r_"):
        with pytest.raises(ValueError):
            api.kv_values(prefix)
    assert len(api.asked) == 1


def test_statuses_machines_inflight_and_heartbeats_read_their_prefix_once():
    answers = {
        "/kv/?prefix=voynich%2Fstatus%2F&values=1": {"voynich/status/a": {"host": "x", "time": 1.0, "text": "t"}},
        "/kv/?prefix=voynich%2Fmachine%2F&values=1": {"voynich/machine/vps": {"time": 2.0, "slots": 3}},
        "/kv/?prefix=voynich%2Finflight%2F&values=1": {"voynich/inflight/a": {"receipt": "r", "host": "x", "pid": 1}, "voynich/inflight/junk": "text"},
        "/kv/?prefix=voynich%2Fheartbeat%2F&values=1": {"voynich/heartbeat/a": 12.5},
        "/kv/?prefix=voynich%2Fcommand%2F&values=1": {"voynich/command/t14": {"command": "pause"}},
        "/kv/?prefix=voynich%2Fcommand_ack%2F&values=1": {"voynich/command_ack/t14": {"command": "pause", "text": "ok"}},
    }
    api = Recorded({path: json.dumps(value).encode() for path, value in answers.items()})
    assert api.statuses() == {"a": {"host": "x", "time": 1.0, "text": "t"}}
    assert api.machines() == {"vps": {"time": 2.0, "slots": 3}}
    assert api.inflight() == {"a": {"receipt": "r", "host": "x", "pid": 1}}
    assert api.heartbeats() == {"a": 12.5}
    assert api.commands() == {"t14": {"command": "pause"}} and api.command_acks()["t14"]["text"] == "ok"
    assert len(api.asked) == 6


def test_peek_in_flight_and_version_shapes():
    api = Recorded({
        "/queue/sqs/voynich_lamac/peek?amount=2000&topic=hruba": json.dumps([{"receipt": "r1", "topic": "hruba", "content_str": "hruba: --shard 0"}]).encode(),
        "/queue/sqs/voynich_lamac/peek?amount=50": b"[]",
        "/queue/sqs/voynich_lamac/in_flight": json.dumps([{"receipt": "r2", "topic": "cpu", "age_s": 81.5, "timeout_s": 172800}]).encode(),
        "/version": b'"0.6.19"',
    })
    assert api.peek(2000, "hruba")[0]["content_str"] == "hruba: --shard 0"
    assert api.peek() == []
    assert api.inflight_messages() == [{"receipt": "r2", "topic": "cpu", "age_s": 81.5, "timeout_s": 172800}]
    assert api.version() == "0.6.19"


def test_in_flight_lists_orphans_and_puts_back_only_old_ones(capsys):
    class Queue(lamac_api.Api):
        def __init__(self):
            object.__setattr__(self, "returned", [])

        def inflight(self):
            return {"jadro_letter_ofr": {"receipt": "r1", "host": "vps", "pid": 9}}

        def inflight_messages(self, topic=None):
            return [{"receipt": "r1", "topic": "cpu", "age_s": 900.0, "timeout_s": 172800}, {"receipt": "r2", "topic": "cpu", "age_s": 4000.0, "timeout_s": 0}, {"receipt": "r3", "topic": "hruba", "age_s": 10.0, "timeout_s": 172800}]

        def put_back(self, receipt):
            self.returned.append(receipt)
            return True

    api = Queue()
    lamac_api.show_inflight_messages(api, put_back=False)
    out = capsys.readouterr().out
    assert "jadro_letter_ofr @vps PID 9" in out and "NO RECORD" in out and "just taken" in out and api.returned == []
    lamac_api.show_inflight_messages(api, put_back=True)
    assert api.returned == ["r2"]


def test_tagged_sieve_has_its_own_name_and_stays_in_the_sieve_topic():
    line = "sito: --shard 599 --shards 600 --lang ofr --cuts 23+12 --programs wheel_programs_list_v2.jsonl --tag v2"
    assert queue.job_name(line.split()) == "sito_599of600_ofr_c23-12_v2_m3"
    assert queue.job_name(["sito:", "--shard", "3", "--shards", "120", "--lang", "ofr", "--cuts", "23"]) == "sito_3of120_ofr_c23_m3"
    assert queue.job_name(["sito:", "--plant", "k2 below proj_below", "--shards", "1800", "--tag", "v2"]) == "sito_plant_0of1800_ofr_c23_v2_m3"
    assert lamac_api.topic_of(line) == "sito"
    assert queue.topic_of_name("sito_599of600_ofr_c23-12_v2_m3", ()) == "sito"


def test_a_stale_local_checkpoint_of_a_job_the_store_forgot_is_removed_and_the_job_runs(data_dir, monkeypatch):
    """The job was put aside (forgotten in the store) and queued again under the same name; another machine still
    holds the old finished copy on disk. It must not be acked as done from that copy."""
    # The first runner's PIDs are fake; a real process with PID 1000 (a fresh boot) made the second runner see the job held here.
    monkeypatch.setattr(queue, "pid_alive", lambda pid: False)
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    stale = data_dir / "checkpoints" / "jadro_letter_ofr.json"
    stale.write_text(json.dumps({"finished": True, "done": {"rukopis:states": {"bits": 3.0}}}))
    r, procs = runner(api, slots=1)
    r.round()
    assert [j.name for j, _ in procs] == ["jadro_letter_ofr"]
    assert not stale.exists() and api.results == []
    api.add("jadro: --unit syllable --lang ofr")
    api.checkpoints["jadro_syllable_ofr"] = {"finished": True}
    r2, procs2 = runner(api, slots=1)
    r2.round()
    assert procs2 == [] and api.results[-1]["name"] == "jadro_syllable_ofr"


def record_setpriority(monkeypatch, refused: set[int] = frozenset(), in_effect: int = 7) -> list[tuple[int, int]]:
    """os.setpriority recorded as (pid, niceness), PermissionError for the pids in `refused` (0 is the runner)."""
    calls = []

    def setpriority(which, pid, nice):
        assert which == queue.os.PRIO_PROCESS
        if pid in refused:
            raise PermissionError(13, "Permission denied")
        calls.append((pid, nice))

    monkeypatch.setattr(queue.os, "setpriority", setpriority)
    monkeypatch.setattr(queue.os, "getpriority", lambda which, pid: in_effect)
    return calls


def three_topics_running(slots: int = 3) -> tuple[FakeApi, Runner, list, list]:
    """A cpu job, a brute-force shard and a sieve shard running (launched in this order: PIDs 1000, 1001, 1002)."""
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("hruba: --shard 0 --shards 4 --lang latin")
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=slots, tables=["hruba", "sito"])
    r.all_cores = True
    sent = []
    r.kill = lambda pid, sig: sent.append((pid, sig))
    r.round()
    return api, r, procs, sent


def test_nice_order_renices_the_runner_and_every_running_job(data_dir, monkeypatch):
    calls = record_setpriority(monkeypatch)
    api, r, _, _ = three_topics_running()
    api.send_command("here", "nice", 7)
    assert r.obey() is None
    assert calls == [(0, 7), (1000, 7), (1001, 7), (1002, 7)]
    assert api.kv["voynich/command_ack/here"]["text"] == "nice 7 runner set, 3 jobs set; in effect 7"
    assert api.runner_setting("nice") == 7
    r.round()
    assert api.kv["voynich/machine/here"]["nice"] == 7


def test_nice_lowered_unprivileged_is_answered_not_crashed(data_dir, monkeypatch):
    """Under systemd Nice=19 the runner may not go back down: the kernel refuses, the order is answered."""
    calls = record_setpriority(monkeypatch, refused={0, 1001}, in_effect=19)
    api, r, _, _ = three_topics_running()
    api.send_command("here", "nice", 5)
    r.obey()
    assert calls == [(1000, 5), (1002, 5)]
    assert api.kv["voynich/command_ack/here"]["text"] == "nice 5 refused for the runner (unprivileged), 2 jobs set, 1 refused (unprivileged); in effect 19"


def test_slots_lowered_stops_the_surplus_lowest_topic_first_without_cooldown(data_dir):
    api, r, procs, sent = three_topics_running()
    api.send_command("here", "slots", 1)
    r.obey()
    assert r.slots == 1 and api.runner_setting("slots") == 1
    assert api.kv["voynich/command_ack/here"]["text"] == "slots 1; 2 of 3 running jobs stop one a round, lowest topic first"
    r.round()
    assert sent == [(1002, queue.signal.SIGTERM)]
    assert api.kv["voynich/machine/here"]["slots"] == 1
    r.round()
    assert sent == [(1002, queue.signal.SIGTERM), (1001, queue.signal.SIGTERM)]
    r.round()
    assert len(sent) == 2
    procs[1][1].returncode = queue.STOPPED
    procs[2][1].returncode = queue.STOPPED
    r.round()
    assert list(r.running) == ["jadro_letter_ofr"] and r.failed_at == {} and len(procs) == 3
    assert sorted(t for _, _, t in api.visible) == ["hruba", "sito"]
    assert api.kv["voynich/machine/here"]["running"] == 1


def test_slots_raised_fills_the_next_round_and_is_capped_at_the_cores(data_dir, monkeypatch):
    monkeypatch.setattr(queue.os, "cpu_count", lambda: 4)
    api = FakeApi()
    for unit in ("letter", "syllable", "word"):
        api.add(f"jadro: --unit {unit} --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    assert len(procs) == 1
    api.send_command("here", "slots", 2)
    r.obey()
    assert api.kv["voynich/command_ack/here"]["text"] == "slots 2"
    r.round()
    assert len(procs) == 2 and api.kv["voynich/machine/here"]["slots"] == 2
    api.send_command("here", "slots", 9)
    r.obey()
    assert r.slots == 3 and api.runner_setting("slots") == 3
    assert api.kv["voynich/command_ack/here"]["text"] == "slots 3 (asked 9: one core stays free)"


def test_nice_and_slots_outlive_the_runner(data_dir, monkeypatch):
    """A re-exec (restart, deploy) builds a fresh runner: it reads both from the store, the slots override --slots."""
    calls = record_setpriority(monkeypatch)
    api, r, _, _ = three_topics_running()
    api.send_command("here", "slots", 2)
    r.obey()
    api.send_command("here", "nice", 12)
    r.obey()
    fresh, _ = runner(api, slots=3)
    fresh.all_cores = True
    calls.clear()
    fresh.restore_settings()
    assert fresh.slots == 2 and calls == [(0, 12)]


def test_slots_all_lifts_the_cap_outlives_the_runner_and_spare_puts_it_back(data_dir, monkeypatch):
    monkeypatch.setattr(queue.os, "cpu_count", lambda: 4)
    api = FakeApi()
    r, _ = runner(api, slots=1)
    api.send_command("here", "slots", 9)
    r.obey()
    assert r.slots == 3 and api.kv["voynich/command_ack/here"]["text"] == "slots 3 (asked 9: one core stays free)"
    api.send_command("here", "slots", "all")
    r.obey()
    assert r.all_cores and r.slots == 4
    assert api.kv["voynich/command_ack/here"]["text"] == "slots 4, every core (all_cores true)"
    r.round()
    assert api.kv["voynich/machine/here"]["all_cores"] is True
    fresh, _ = runner(api, slots=1)
    fresh.restore_settings()
    assert fresh.all_cores and fresh.slots == 4
    api.send_command("here", "slots", "spare")
    fresh.obey()
    assert not fresh.all_cores and fresh.slots == 3
    assert api.kv["voynich/command_ack/here"]["text"] == "slots 3, one core stays free (all_cores false)"
    again, _ = runner(api, slots=4)
    again.all_cores = True
    api.kv.pop("voynich/slots/here")
    again.restore_settings()
    assert not again.all_cores and again.slots == 3
    api.send_command("here", "slots", "every")
    again.obey()
    assert api.kv["voynich/command_ack/here"]["text"] == "slots 'every' refused: at least 1, or all or spare"


def test_main_restores_the_stored_settings(data_dir, monkeypatch):
    import argparse
    calls = record_setpriority(monkeypatch)
    seen = []
    previous = queue.signal.getsignal(queue.signal.SIGTERM)
    api = FakeApi()
    api.set_runner_setting("slots", 1)
    api.set_runner_setting("nice", 15)
    monkeypatch.setattr(queue, "parse_args", lambda: argparse.Namespace(drain=False, slots=3, all_cores=True, mem_floor=0, python="python3"))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(Runner, "adopt_running", lambda self: None)
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(Runner, "round", lambda self: (seen.append(self.slots), os.kill(os.getpid(), queue.signal.SIGTERM)))
    monkeypatch.setattr(Runner, "drain", lambda self: None)
    try:
        queue.main()
    finally:
        queue.signal.signal(queue.signal.SIGTERM, previous)
    assert seen == [1] and calls == [(0, 15)]


@pytest.mark.parametrize(("command", "value", "answer"), [
    ("nice", 20, "nice 20 refused: the niceness is 0..19"),
    ("nice", -3, "nice -3 refused: the niceness is 0..19"),
    ("nice", "x", "nice 'x' refused: the niceness is 0..19"),
    ("slots", 0, "slots 0 refused: at least 1, or all or spare"),
    ("slots", None, "slots None refused: at least 1, or all or spare"),
])
def test_out_of_range_orders_are_refused(data_dir, monkeypatch, command, value, answer):
    calls = record_setpriority(monkeypatch)
    api = FakeApi()
    r, _ = runner(api, slots=2)
    api.send_command("here", command, value)
    assert r.obey() is None
    assert api.kv["voynich/command_ack/here"]["text"] == answer
    assert calls == [] and r.slots == 2 and api.runner_setting(command) is None


@pytest.fixture
def clock(monkeypatch):
    now = [1_000_000.0]
    monkeypatch.setattr(queue.time, "time", lambda: now[0])
    return now


def test_core_time_is_reported_every_ten_minutes_by_the_running_jobs(data_dir, clock):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    api.add("jadro: --unit syllable --lang ofr")
    r, _ = runner(api, slots=2)
    start = clock[0]
    r.round()
    clock[0] = start + queue.METRIC_EVERY - 1
    r.round()
    assert api.metric_calls == []

    clock[0] = start + queue.METRIC_EVERY
    r.round()
    assert api.metric_calls == [("voynich_core_10min", 2, {"host": "here"}), ("voynich_core_10min_total", 2, None)]
    beat = api.kv["voynich/machine/here"]
    assert beat["metric_at"] == start + queue.METRIC_EVERY and beat["metric_cores"] == 2

    clock[0] = start + queue.METRIC_EVERY + 300
    r.round()
    assert len(api.metric_calls) == 2
    clock[0] = start + 2 * queue.METRIC_EVERY
    r.round()
    assert len(api.metric_calls) == 4


def test_ticks_missed_while_the_machine_stood_are_not_caught_up(data_dir, clock):
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    r, _ = runner(api, slots=1)
    r.round()
    clock[0] += 5 * 3600
    r.round()
    r.round()
    assert api.metric_calls == [("voynich_core_10min", 1, {"host": "here"}), ("voynich_core_10min_total", 1, None)]
    assert r.metric_due == clock[0] + queue.METRIC_EVERY


def test_no_core_time_is_sent_without_running_jobs(data_dir, clock):
    api = FakeApi()
    r, _ = runner(api)
    r.paused = True
    r.round()
    clock[0] += queue.METRIC_EVERY
    r.round()
    assert api.metric_calls == [] and api.kv["voynich/machine/here"]["metric_at"] is None


def test_a_failing_report_is_logged_once_an_hour_and_the_round_goes_on(data_dir, clock, monkeypatch):
    lines = []
    monkeypatch.setattr(queue, "log", lines.append)
    api = FakeApi(metric_error=urllib.error.HTTPError("fake", 502, "Bad Gateway", None, None))
    api.add("jadro: --unit letter --lang ofr")
    r, _ = runner(api, slots=1)
    r.round()
    for _ in range(3):
        clock[0] += queue.METRIC_EVERY
        r.round()
        assert api.kv["voynich/machine/here"]["time"] == clock[0]
    failures = [line for line in lines if line.startswith("metrics:")]
    assert len(failures) == 1 and "HTTPError" in failures[0]

    clock[0] += queue.METRIC_FAILURE_EVERY
    r.round()
    assert len([line for line in lines if line.startswith("metrics:")]) == 2
    assert api.kv["voynich/machine/here"]["metric_at"] is None


def test_a_token_without_the_metrics_claim_is_said_once(data_dir, clock, monkeypatch):
    lines = []
    monkeypatch.setattr(queue, "log", lines.append)
    api = FakeApi(metric_error=urllib.error.HTTPError("fake", 403, "Forbidden", None, None))
    api.add("jadro: --unit letter --lang ofr")
    r, _ = runner(api, slots=1)
    r.round()
    for _ in range(2):
        clock[0] += queue.METRIC_FAILURE_EVERY
        r.round()
    assert [line for line in lines if line.startswith("metrics")] == ["metrics: token lacks METRICS_ALL, see lamac_api_setup.py claims"]


def test_not_yet_is_deferred_and_returns_after_its_delay(data_dir, monkeypatch):
    api = FakeApi()
    api.add("kostra_p2: --job kostra_p2_d_g2_f")
    r, procs = runner(api, slots=1)
    r.round()
    (data_dir / f"lamac_{procs[0][0].name}.err").write_text("not yet: floor 1 has no checkpoint x: queue floor 2 after floor 1\n")
    procs[0][1].returncode = queue.NOT_YET
    r.round()
    assert api.dlq == [] and api.inflight() == {} and len(procs) == 1
    assert api.visible == [] and [t for _, t in api.in_flight.values()] == [lamac_api.LATER_TOPIC]
    assert api.kv[f"voynich/deferred/{procs[0][0].name}"]["count"] == 1
    r.round()
    assert len(procs) == 1

    api.expire(lamac_api.LATER_TOPIC)
    monkeypatch.setattr(lamac_api.time, "time", lambda: time.monotonic() + 10 ** 10)
    r.round()
    assert len(procs) == 2 and procs[1][0].args == procs[0][0].args and procs[1][0].name == procs[0][0].name


def test_not_yet_too_often_goes_to_the_dlq(data_dir):
    api = FakeApi()
    api.add("kostra_p3: --job kostra_p3_d_g2_f")
    r, procs = runner(api, slots=1)
    r.round()
    name = procs[0][0].name
    api.kv[f"voynich/deferred/{name}"] = {"count": queue.DEFER_LIMIT}
    procs[0][1].returncode = queue.NOT_YET
    r.round()
    assert api.visible == [] and api.in_flight == {} and api.inflight() == {}
    assert api.dlq[0]["name"] == name and api.dlq[0]["code"] == queue.NOT_YET and "never came" in api.dlq[0]["traceback"]
    assert f"voynich/deferred/{name}" not in api.kv


def test_a_deferred_message_not_yet_due_stays_out_of_sight():
    api = FakeApi()
    api.defer("jadro: --unit letter --lang ofr", "cpu", 900)
    api.expire(lamac_api.LATER_TOPIC)
    assert api.take_due() == [] and api.visible == []


def test_bundle_carries_json_data_and_the_deploy_installs_and_verifies_it(tmp_path):
    api = bundle_api(tmp_path, {"lamac.py": "new lamac", "sieve_targets.json": '{"a": 1}', "notes.md": "n"})
    manifest = api.kv["voynich/code/v1/manifest"]
    assert sorted(manifest["sha256"]) == ["lamac.py", "sieve_targets.json"]
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old lamac", "stale.json": "{}", "INDEX.md": "doc"})
    assert queue.install_bundle(api, "v1", scripts) == "deployed v1: 2 scripts verified, tree swapped"
    assert tree_snapshot(scripts) == {"INDEX.md": b"doc", "lamac.py": b"new lamac", "sieve_targets.json": b'{"a": 1}'}
    (scripts / "sieve_targets.json").write_text('{"a": 2}')
    assert queue.running_version(scripts)[1] is None or queue.running_version(scripts)[1].endswith("+dirty")


def test_unpack_refuses_a_file_neither_py_nor_json(tmp_path):
    import io
    import tarfile

    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        info = tarfile.TarInfo("notes.md")
        info.size = 1
        tar.addfile(info, io.BytesIO(b"n"))
    with pytest.raises(ValueError, match="notes.md"):
        queue.unpack_bundle(buffer.getvalue())


class FlakyConnection:
    """An HTTP connection that fails its next exchanges with the given errors, then answers `{}`; every request is recorded."""

    def __init__(self, errors: list[Exception], asked: list[str]):
        self.errors, self.asked = errors, asked

    def request(self, method, path, body=None, headers=None):
        self.asked.append(f"{method} {path}")

    def getresponse(self):
        if self.errors:
            raise self.errors.pop(0)
        return FakeResponse()


class FakeResponse:
    status, reason, headers = 200, "OK", {}

    def read(self):
        return b"{}"


def flaky_api(monkeypatch, errors: list[Exception]) -> tuple[lamac_api.Api, list[str]]:
    asked = []
    api = lamac_api.Api("https://store.invalid", "", "token", "here")
    monkeypatch.setattr(lamac_api.Api, "connection", lambda self, base: self.link.append(FlakyConnection(errors, asked)) or self.link[0] if not self.link else self.link[0])
    return api, asked


def test_a_broken_exchange_is_a_connection_error_the_runner_catches(monkeypatch):
    """24 Oct 2026: an http.client error is no OSError; it went past every handler and ended the runners of all machines."""
    api, asked = flaky_api(monkeypatch, [http.client.IncompleteRead(b""), http.client.BadStatusLine("")])
    with pytest.raises(ConnectionError, match="BadStatusLine") as caught:
        api.call("GET", "/kv/x")
    assert isinstance(caught.value, queue.API_ERRORS) and asked == ["GET /kv/x", "GET /kv/x"]
    api, asked = flaky_api(monkeypatch, [http.client.IncompleteRead(b"")])
    with pytest.raises(ConnectionError, match="IncompleteRead"):
        api.call("POST", "/queue/x")
    assert asked == ["POST /queue/x"]


def test_a_stale_connection_is_retried_but_a_take_is_never_repeated(monkeypatch):
    """A take whose answer was lost may have taken the message: a second take would leave that one in flight without a record."""
    api, asked = flaky_api(monkeypatch, [http.client.RemoteDisconnected("closed")])
    assert api.call("GET", "/kv/x") == {} and asked == ["GET /kv/x", "GET /kv/x"]
    api, asked = flaky_api(monkeypatch, [http.client.RemoteDisconnected("closed")])
    with pytest.raises(ConnectionError):
        api.take_job("cpu")
    assert asked == [f"GET /queue/sqs/{lamac_api.QUEUE}/message?topic=cpu"]


def crashing_start(api: FakeApi, monkeypatch, error: BaseException) -> list:
    """main() whose first round raises `error`; the re-exec recorded with the mark it sets, the sleeps skipped."""
    import argparse
    execs = []
    monkeypatch.delenv(queue.REEXEC_ENV, raising=False)
    monkeypatch.setattr(queue, "catch_up_code", lambda api, scripts: None)
    monkeypatch.setattr(queue, "parse_args", lambda: argparse.Namespace(drain=False, slots=1, all_cores=True, mem_floor=0, python="python3"))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)

    def failing_round(self):
        raise error

    def fake_execv(path, argv):
        execs.append(os.environ.get(queue.REEXEC_ENV))
        raise Execed

    monkeypatch.setattr(Runner, "round", failing_round)
    monkeypatch.setattr(queue.os, "execv", fake_execv)
    previous = queue.signal.getsignal(queue.signal.SIGTERM)
    try:
        queue.main()
    except Execed:
        pass
    finally:
        queue.signal.signal(queue.signal.SIGTERM, previous)
    return execs


def test_a_round_that_fails_unexpectedly_re_executes_the_runner_and_keeps_the_jobs(data_dir, monkeypatch):
    """The runner's end would let systemd (KillMode=mixed) SIGKILL every job; a re-exec keeps them as its children."""
    api = FakeApi()
    api.add("jadro: --unit states64 --lang ofr")
    receipt, _ = api.take_job("cpu")
    api.mark_inflight("jadro_states64_ofr", receipt, os.getpid(), "t")
    killed = []
    monkeypatch.setattr(queue.os, "kill", lambda pid, sig: sig and killed.append((pid, sig)))
    monkeypatch.setattr(queue, "breaker_processes", dict)
    execs = crashing_start(api, monkeypatch, KeyError("boom"))
    assert execs == ["1"] and killed == []
    assert "voynich/inflight/jadro_states64_ofr" in api.kv and api.in_flight
    sent = api.kv[f"voynich/log/{api.host}"]
    assert "runner failed, re-executing it so its jobs go on" in sent and "KeyError: 'boom'" in sent and "restarting:" in sent


def test_a_store_error_in_a_round_is_logged_and_the_runner_goes_on(data_dir, monkeypatch):
    execs = []

    def two_rounds(self):
        execs.append("round")
        if len(execs) == 1:
            raise ConnectionError("GET /kv/x: IncompleteRead: IncompleteRead(0 bytes read)")
        os.kill(os.getpid(), queue.signal.SIGTERM)

    monkeypatch.setattr(Runner, "drain", lambda self: None)
    api = FakeApi()
    import argparse
    monkeypatch.delenv(queue.REEXEC_ENV, raising=False)
    monkeypatch.setattr(queue, "catch_up_code", lambda api, scripts: None)
    monkeypatch.setattr(queue, "parse_args", lambda: argparse.Namespace(drain=False, slots=1, all_cores=True, mem_floor=0, python="python3"))
    monkeypatch.setattr(queue.Api, "from_config", staticmethod(lambda: api))
    monkeypatch.setattr(queue, "table_topics", list)
    monkeypatch.setattr(memory, "available_mb", lambda: 5000)
    monkeypatch.setattr(queue, "POLL_SECONDS", 0)
    monkeypatch.setattr(Runner, "start_heartbeats", lambda self, api: None)
    monkeypatch.setattr(Runner, "round", two_rounds)
    monkeypatch.setattr(queue.os, "execv", lambda path, argv: pytest.fail("no re-exec for a store error"))
    previous = queue.signal.getsignal(queue.signal.SIGTERM)
    try:
        queue.main()
    finally:
        queue.signal.signal(queue.signal.SIGTERM, previous)
    assert execs == ["round", "round"]
    assert any("round failed, retrying shortly: ConnectionError" in line for line in queue.LOG_TAIL)


def test_the_log_tail_reads_across_a_restart(data_dir, monkeypatch):
    monkeypatch.setattr(queue, "LOG_TAIL", queue.deque(maxlen=queue.LOG_LINES))
    api = FakeApi()
    api.put_log("12:00:00 the old process\n12:00:01 restarting: python lamac_queue.py")
    queue.log("own line before the store answered")
    r, _ = runner(api)
    r.resume_log()
    assert list(queue.LOG_TAIL)[-3:] == ["12:00:00 the old process", "12:00:01 restarting: python lamac_queue.py", list(queue.LOG_TAIL)[-1]]
    assert list(queue.LOG_TAIL)[-1].endswith("own line before the store answered")


def test_a_taken_message_whose_start_fails_goes_back_into_the_queue(data_dir):
    """No record names a message between its take and mark_inflight: a failure there left it in flight for 48 hours."""
    api = FakeApi()
    api.add("jadro: --unit letter --lang ofr")
    r, _ = runner(api, slots=1)

    def broken_launch(job, python):
        raise OSError("fork failed")

    r.launch = broken_launch
    with pytest.raises(OSError, match="fork failed"):
        r.round()
    assert [l for _, l, _ in api.visible] == ["jadro: --unit letter --lang ofr"] and api.in_flight == {}


def test_a_try_gone_while_no_runner_watched_it_goes_back_not_as_a_result(data_dir, monkeypatch):
    """24 Oct 2026: the tries of the agents came back as `exit code -1000 … 0 done` results after the runner's restart."""
    api = FakeApi()
    name = "try_check_20261024T103216_ba0ff3"
    api.add(f"try: {'0' * 64} {name} 3600 any check")
    receipt, line = api.take_job(lamac_api.TRY_TOPIC)
    api.mark_inflight(name, receipt, 4242, "t")

    def not_a_child(pid, flags):
        raise ChildProcessError

    monkeypatch.setattr(queue.os, "waitpid", not_a_child)
    monkeypatch.setattr(queue, "pid_alive", lambda pid: False)
    r, _ = runner(api, slots=1)
    r.adopt_running()
    r.settle_ended()
    assert api.results == [] and [l for _, l, _ in api.visible] == [line] and f"voynich/inflight/{name}" not in api.kv


def test_a_message_with_no_job_goes_to_the_dead_letter_queue_and_the_round_goes_on(data_dir):
    """24 Oct 2026: messages with no words in `cpu` made launch fail on args[0] and took every runner down."""
    api = FakeApi()
    api.visible.append(("e0", "", "cpu"))
    api.visible.append(("e1", "jadro: --unit 'letter", "cpu"))
    api.add("jadro: --unit letter --lang ofr")
    r, procs = runner(api, slots=1)
    r.round()
    assert [d["code"] for d in api.dlq] == [queue.UNRUNNABLE, queue.UNRUNNABLE]
    assert {"e0", "e1"} <= set(api.acked)
    assert [j.name for j, _ in procs] == ["jadro_letter_ofr"]


def pressure_runner(api: FakeApi, lines: list[str], free: int, rss: dict[int, tuple[int, int]], slots: int = 2) -> tuple[Runner, list, list, dict]:
    """The jobs launched with 8000 MB free (floor 1200), then the free memory set to `free`; every job's (RSS, HWM) from `rss`, the signals into a list."""
    memory = {"free": 8000}
    r, procs = runner(api, slots=slots, free_mb=lambda: memory["free"], rss=lambda pid: rss.get(pid))
    kills = []
    r.kill = lambda pid, sig: kills.append((pid, sig))
    for line in lines:
        api.add(line)
    r.round()
    memory["free"] = free
    return r, procs, kills, memory


LETTER = "jadro: --unit letter --lang ofr"
SYLLABLE = "jadro: --unit syllable --lang ofr"


def test_below_the_floor_the_job_most_over_its_estimate_gets_sigterm_not_the_biggest(data_dir, capsys):
    """
    Free memory fell below the 1200 MB floor. The letter job (trusted at 2000 MB) holds 2400 MB, 400 over its
    estimate; the syllable job (untrusted, MEM_DEFAULT_MB) holds 1300 MB, 700 over: the syllable job gets SIGTERM
    and is flagged with its high-water mark, the bigger letter job runs on. One log line.
    """
    api = FakeApi()
    api.kv["voynich/mem/jadro_letter_ofr"] = {"peak_mb": 2000, "samples": 100}
    r, procs, kills, _ = pressure_runner(api, [LETTER, SYLLABLE], 1000, {1000: (2400, 2400), 1001: (1300, 1350)})
    assert [j.name for j, _ in procs] == ["jadro_letter_ofr", "jadro_syllable_ofr"]
    r.immediately_relieve_memory_pressure()
    assert kills == [(1001, queue.signal.SIGTERM)]
    assert r.running["jadro_syllable_ofr"].stopping and not r.running["jadro_letter_ofr"].stopping
    assert r.pressure_stops["jadro_syllable_ofr"].mb == 1350
    lines = [line for line in capsys.readouterr().out.splitlines() if "memory pressure" in line]
    assert len(lines) == 1 and "jadro_syllable_ofr: memory pressure, free 1000 MB below the floor 1200 MB, the job holds 1300 MB against its estimate 600 MB: SIGTERM" in lines[0]


def test_above_the_floor_no_job_is_stopped_however_far_it_outgrew_its_estimate(data_dir):
    """A machine with memory to spare: a job at five times its estimate runs on, at 1300 MB free as at 30 GB."""
    api = FakeApi()
    r, _, kills, memory = pressure_runner(api, [SYLLABLE], 1300, {1000: (3000, 3000)})
    for _ in range(5):
        r.immediately_relieve_memory_pressure()
    memory["free"] = 30000
    r.immediately_relieve_memory_pressure()
    assert kills == [] and r.pressure_stops == {} and not r.running["jadro_syllable_ofr"].stopping


def test_pressure_from_outside_the_jobs_stops_none_and_says_so_once(data_dir, capsys):
    """
    400 MB free, far below the floor, but both jobs stay within their estimates: the API or another service took
    the memory. However long it lasts, no job is stopped (the kernel decides, as before), and the log says it once.
    """
    api = FakeApi()
    r, _, kills, _ = pressure_runner(api, [LETTER, SYLLABLE], 400, {1000: (500, 500), 1001: (590, 600)})
    for _ in range(10):
        r.immediately_relieve_memory_pressure()
    assert kills == [] and r.pressure_stops == {}
    said = [line for line in capsys.readouterr().out.splitlines() if "memory pressure" in line]
    assert len(said) == 1 and "no job above its estimate: none stopped" in said[0]


def test_one_stop_at_a_time_and_sigkill_after_the_grace_or_below_half_the_floor(data_dir, clock):
    api = FakeApi()
    r, _, kills, memory = pressure_runner(api, [LETTER, SYLLABLE], 1000, {1000: (1500, 1500), 1001: (1400, 1400)})
    r.immediately_relieve_memory_pressure()
    assert kills == [(1000, queue.signal.SIGTERM)]
    clock[0] += queue.PRESSURE_GRACE_SECONDS - 1
    r.immediately_relieve_memory_pressure()
    assert kills == [(1000, queue.signal.SIGTERM)]
    clock[0] += 1
    r.immediately_relieve_memory_pressure()
    assert kills == [(1000, queue.signal.SIGTERM), (1000, queue.signal.SIGKILL)]
    clock[0] += queue.PRESSURE_SETTLE_SECONDS - 1
    r.immediately_relieve_memory_pressure()
    assert len(kills) == 2
    clock[0] += 1
    r.immediately_relieve_memory_pressure()
    assert kills[-1] == (1001, queue.signal.SIGTERM)
    memory["free"] = 599
    r.immediately_relieve_memory_pressure()
    assert kills[-1] == (1001, queue.signal.SIGKILL) and len(kills) == 4


@pytest.mark.parametrize("returncode", [queue.STOPPED, -queue.signal.SIGKILL, -queue.signal.SIGTERM])
def test_a_pressure_stop_flags_the_job_defers_it_and_is_no_kill_unasked(data_dir, clock, returncode):
    """
    Saved and exited STOPPED, or killed after the grace: the flag {mb, host, time, stops, family}, the family's peak
    raised in the store, the line out of sight until every runner has read the flag, an hour away from this
    machine; no DLQ, no count of kills unasked.
    """
    api = FakeApi()
    r, procs, _, memory = pressure_runner(api, [SYLLABLE], 1000, {1000: (1500, 1700)}, slots=1)
    r.immediately_relieve_memory_pressure()
    procs[0][1].returncode = returncode
    memory["free"] = 8000
    r.round()
    flag = api.kv["voynich/memneed/jadro_syllable_ofr"]
    assert (flag["mb"], flag["stops"], flag["host"], flag["family"]) == (1700, 1, "here", "jadro_syllable_ofr")
    assert api.kv["voynich/mem/jadro_syllable_ofr"]["peak_mb"] == 1700
    assert "voynich/killed/jadro_syllable_ofr" not in api.kv and api.dlq == [] and api.inflight() == {}
    assert "jadro_syllable_ofr" in r.failed_at and r.pressure_stops == {}
    assert [line for _, line, topic in api.visible if topic == "cpu"] == [] and len(procs) == 1
    clock[0] += queue.MEMNEED_READ_EVERY + 1
    api.expire(lamac_api.LATER_TOPIC)
    assert api.take_due() == [SYLLABLE]


def test_the_pressure_stop_limit_th_stop_sends_the_job_to_the_dlq(data_dir):
    api = FakeApi()
    api.kv["voynich/memneed/jadro_syllable_ofr"] = {"mb": 900, "host": "vps", "time": "t", "stops": queue.PRESSURE_STOP_LIMIT - 1, "family": "jadro_syllable_ofr"}
    r, procs, kills, _ = pressure_runner(api, [SYLLABLE], 1000, {1000: (1500, 1500)}, slots=1)
    assert r.running["jadro_syllable_ofr"].expected_mb == 1350
    r.immediately_relieve_memory_pressure()
    assert kills == [(1000, queue.signal.SIGTERM)]
    procs[0][1].returncode = queue.STOPPED
    r.round()
    assert [d["name"] for d in api.dlq] == ["jadro_syllable_ofr"] and "stopped 3 times by the memory pressure watch" in api.dlq[0]["traceback"]
    assert "voynich/memneed/jadro_syllable_ofr" not in api.kv and api.visible == [] and api.inflight() == {}


def test_a_small_machine_leaves_a_flagged_job_to_a_big_one(data_dir, capsys):
    """
    The letter job held 2000 MB where it was stopped, so it needs 3000 MB: a 4 GB machine (3500 free less the 1200
    floor) puts it back and takes the sieve shard below it; a 30 GB machine takes it.
    """
    api = FakeApi()
    api.prio = {"topics": ["cpu", "sito"], "pomalu": []}
    api.kv["voynich/memneed/jadro_letter_ofr"] = {"mb": 2000, "host": "vps", "time": "t", "stops": 1, "family": "jadro_letter_ofr"}
    api.add(LETTER)
    api.add("sito: --shard 0 --shards 120 --lang ofr --cuts 23")
    small, small_procs = runner(api, slots=2, tables=["sito"], free_mb=lambda: 3500)
    small.round()
    assert [j.name for j, _ in small_procs] == ["sito_0of120_ofr_c23_m3"]
    assert [line for _, line, _ in api.visible] == [LETTER]
    assert "jadro_letter_ofr (memory flag) ~3000 MB" in capsys.readouterr().out
    big, big_procs = runner(api, slots=2, free_mb=lambda: 30000)
    big.round()
    assert [j.name for j, _ in big_procs] == ["jadro_letter_ofr"]
    assert big.running["jadro_letter_ofr"].expected_mb == 3000
    assert api.kv["voynich/inflight/jadro_letter_ofr"]["expected_mb"] == 3000


def test_flags_are_read_in_one_request_per_interval_and_raise_their_family(data_dir, clock):
    """Six jobs over four rounds: one read of the flags, not one per job or round; the flagged job's siblings count its memory at once."""
    api = FakeApi()
    api.kv["voynich/memneed/sito_3of120_ofr_c23_m3"] = {"mb": 1000, "host": "vps", "time": "t", "stops": 1, "family": "sito_Nof120_ofr_c23_m3"}
    for shard in range(6):
        api.add(f"sito: --shard {shard} --shards 120 --lang ofr --cuts 23")
    r, procs = runner(api, slots=3, tables=["sito"], free_mb=lambda: 30000)
    for _ in range(4):
        r.round()
        clock[0] += queue.POLL_SECONDS
    assert len(procs) == 3 and api.prefix_reads == [queue.MEMNEED_PREFIX]
    assert r.need_mb("sito_3of120_ofr_c23_m3") == 1500
    assert r.need_mb("sito_7of120_ofr_c23_m3") == 1000
    clock[0] += queue.MEMNEED_READ_EVERY
    r.need_mb("sito_7of120_ofr_c23_m3")
    assert api.prefix_reads == [queue.MEMNEED_PREFIX] * 2


def test_the_estimate_a_job_was_admitted_with_outlives_a_re_exec(data_dir, monkeypatch):
    """
    After a deploy the job is adopted with the estimate of its launch, not with its family's peak, which by then
    holds its own growth; a record of an older runner without the estimate falls back to that peak.
    """
    api = FakeApi()
    api.kv["voynich/mem/jadro_letter_ofr"] = {"peak_mb": 900, "samples": 100}
    api.add(LETTER)
    r, _ = runner(api, slots=1)
    r.round()
    assert api.kv["voynich/inflight/jadro_letter_ofr"]["expected_mb"] == 900
    api.kv["voynich/mem/jadro_letter_ofr"]["peak_mb"] = 2500
    api.kv["voynich/inflight/jadro_letter_ofr"]["pid"] = os.getpid()

    def not_a_child(pid, flags):
        raise ChildProcessError

    monkeypatch.setattr(queue.os, "waitpid", not_a_child)
    monkeypatch.setattr(queue, "breaker_processes", dict)
    after, _ = runner(api, slots=1)
    after.adopt_running()
    assert after.running["jadro_letter_ofr"].expected_mb == 900
    del api.kv["voynich/inflight/jadro_letter_ofr"]["expected_mb"]
    older, _ = runner(api, slots=1)
    older.adopt_running()
    assert older.running["jadro_letter_ofr"].expected_mb == 2500


def test_a_job_the_kernel_killed_is_flagged_with_its_measured_peak(data_dir):
    api = FakeApi()
    api.add(LETTER)
    r, procs = runner(api, slots=1, rss=lambda pid: (700, 800))
    r.round()
    r.round()
    procs[0][1].returncode = -queue.signal.SIGKILL
    r.round()
    flag = api.kv["voynich/memneed/jadro_letter_ofr"]
    assert (flag["mb"], flag["stops"]) == (800, 0)
    assert api.kv["voynich/killed/jadro_letter_ofr"]["count"] == 1
    assert r.need_mb("jadro_letter_ofr") == 1200


def test_a_try_is_never_stopped_for_memory(data_dir):
    api = FakeApi()
    r, _ = runner(api, slots=1, free_mb=lambda: 400, rss=lambda pid: (3000, 3000))
    kills = []
    r.kill = lambda pid, sig: kills.append((pid, sig))
    r.running["try_probe_20261027T100000"] = queue.Running(queue.Job(["try:", "sha", "try_probe_20261027T100000", "60", "any"]), FakeProc(77), "rt", lamac_api.TRY_TOPIC, expected_mb=600)
    r.immediately_relieve_memory_pressure()
    assert kills == []


def test_the_pressure_watch_thread_looks_again_after_a_failure(data_dir, monkeypatch, capsys):
    monkeypatch.setattr(queue, "PRESSURE_CHECK_EVERY", 0.001)
    r, _ = runner(FakeApi())
    looks = []
    done = queue.threading.Event()

    def look():
        looks.append(1)
        if len(looks) == 1:
            raise OSError("no /proc/meminfo")
        if len(looks) == 3:
            done.set()

    r.immediately_relieve_memory_pressure = look
    r.start_pressure_watch()
    assert done.wait(5)
    assert capsys.readouterr().out.count("memory pressure watch: failed, going on") == 1
