import sys
import json
import time
import shlex
import pytest
import hashlib
import tempfile
from pathlib import Path
from dataclasses import dataclass

import lamac_queue as queue
from pool import lamac_api
from test_lamac_queue import runner
from test_lamac_queue import FakeApi
from test_lamac_queue import data_dir  # noqa: F401
from test_lamac_queue import archived_prefixes_as_data  # noqa: F401

PROBE = b"import sys\nimport deployed_marker\nprint('hello', sys.argv[1:])\nprint('deployed', deployed_marker.VERSION)\n"


@dataclass
class TryApi(FakeApi):
    def fetch_scratch(self, sha):
        return self.kv.get(f"voynich/scratch/{sha}")

    def post_result(self, name, line, status, limit=lamac_api.RESULT_STATUS_LIMIT):
        return super().post_result(name, line, status[-limit:])


class Uploaded(lamac_api.Api):
    """An Api that keeps what goes into the store and the queue instead of sending it."""

    def __init__(self):
        object.__setattr__(self, "stored", {})
        object.__setattr__(self, "queued", [])

    def kv_put_bytes(self, key, data, content_type, ttl=None):
        self.stored[key] = (data, ttl)

    def add_jobs(self, lines, topic=None):
        self.queued.extend((line, topic) for line in lines)
        return ["r0"]


def try_line(sha: str, name: str = "try_probe_1", hosts: str = "any", timeout: int = 60) -> str:
    return shlex.join(["try:", sha, name, str(timeout), hosts, "a", "--b"])


def wait_until_settled(r, api, seconds: float = 20) -> None:
    deadline = time.time() + seconds
    while r.running and time.time() < deadline:
        time.sleep(0.2)
        r.settle_ended()


def leftover_folders(name: str) -> list[Path]:
    return list(Path(tempfile.gettempdir()).glob(f"{name}.*"))


def test_try_uploads_the_script_under_its_sha_and_queues_it_as_urgent(tmp_path, capsys):
    script = tmp_path / "probe.py"
    script.write_bytes(PROBE)
    api = Uploaded()
    lamac_api.submit_try(api, script, ["x", "--y"], None, 3600, 120)
    sha = hashlib.sha256(PROBE).hexdigest()
    assert api.stored == {f"voynich/scratch/{sha}": (PROBE, 3600)}
    (line, topic), = api.queued
    words = shlex.split(line)
    assert topic == "urgent" and lamac_api.topic_of(line) == "urgent"
    assert words[:2] == ["try:", sha] and words[2].startswith("try_probe_") and words[3:] == ["120", "any", "x", "--y"]
    assert f"try --wait {words[2]}" in capsys.readouterr().out


def test_a_try_runs_from_the_store_and_posts_its_output_and_removes_its_folder(data_dir, tmp_path, monkeypatch):  # noqa: F811
    deployed = tmp_path / "scripts"
    deployed.mkdir()
    (deployed / "deployed_marker.py").write_text("VERSION = 'v7'\n")
    monkeypatch.setattr(queue, "CODE_DIR", deployed)
    api = TryApi()
    sha = hashlib.sha256(PROBE).hexdigest()
    api.kv[f"voynich/scratch/{sha}"] = PROBE
    api.add("jadro: --unit states64 --lang ofr")
    api.visible.append(("t0", try_line(sha), "urgent"))
    r, procs = runner(api, slots=1)
    r.python = sys.executable
    r.round()
    assert procs == [] and list(r.running) == ["try_probe_1"]
    wait_until_settled(r, api)
    (result,) = api.results
    assert result["name"] == "try_probe_1"
    assert "exit code 0 on here" in result["status"] and "hello ['a', '--b']" in result["status"] and "deployed v7" in result["status"]
    assert "t0" in api.acked and api.inflight() == {}
    assert leftover_folders("try_probe_1") == []


def test_a_try_runs_with_one_thread_per_math_library(data_dir, monkeypatch):  # noqa: F811
    script = b"import os\nfor name in sorted(os.environ):\n    print(f'{name}={os.environ[name]}')\n"
    sha = hashlib.sha256(script).hexdigest()
    api = TryApi()
    api.kv[f"voynich/scratch/{sha}"] = script
    monkeypatch.setenv("OPENBLAS_NUM_THREADS", "8")
    proc = queue.launch_try(api, queue.Job(shlex.split(try_line(sha, "try_envprobe_1"))), sys.executable)
    try:
        assert proc.wait(timeout=30) == 0
        seen = dict(line.split("=", 1) for line in (queue.try_folder("try_envprobe_1") / "output.txt").read_text().splitlines())
    finally:
        queue.remove_try_folder("try_envprobe_1")
    assert {name: seen.get(name) for name in queue.JOB_THREAD_CAPS} == queue.JOB_THREAD_CAPS
    assert seen["PYTHONPATH"] == str(queue.CODE_DIR)


def test_a_try_whose_script_does_not_match_its_sha_is_refused(data_dir):  # noqa: F811
    api = TryApi()
    sha = hashlib.sha256(PROBE).hexdigest()
    api.kv[f"voynich/scratch/{sha}"] = PROBE + b"print('tampered')\n"
    api.visible.append(("t0", try_line(sha), "urgent"))
    r, _ = runner(api, slots=1)
    r.round()
    assert r.running == {} and api.acked == ["t0"]
    assert api.results[0]["status"].startswith("REFUSED on here: sha256")
    assert leftover_folders("try_probe_1") == []


def test_a_try_that_overruns_its_timeout_is_killed_and_reported(data_dir):  # noqa: F811
    api = TryApi()
    script = b"import time\nprint('started', flush=True)\ntime.sleep(60)\n"
    sha = hashlib.sha256(script).hexdigest()
    api.kv[f"voynich/scratch/{sha}"] = script
    api.visible.append(("t0", try_line(sha, "try_slow_1", timeout=1), "urgent"))
    r, _ = runner(api, slots=1)
    r.python = sys.executable
    r.round()
    wait_until_settled(r, api)
    assert api.results[0]["status"].startswith("timed out after 1 s on here") and "started" in api.results[0]["status"]
    assert leftover_folders("try_slow_1") == []


@pytest.mark.integration
def test_a_paused_try_goes_back_into_the_queue(data_dir, monkeypatch):  # noqa: F811
    monkeypatch.setattr(queue, "DRAIN_SECONDS", 10)
    monkeypatch.setattr(queue, "stop_orphans", lambda *args, **kwargs: [])
    api = TryApi()
    script = b"import time\ntime.sleep(60)\n"
    sha = hashlib.sha256(script).hexdigest()
    api.kv[f"voynich/scratch/{sha}"] = script
    api.visible.append(("t0", try_line(sha, "try_paused_1"), "urgent"))
    r, _ = runner(api, slots=1)
    r.python = sys.executable
    r.round()
    time.sleep(0.5)
    r.stop_jobs("runner paused")
    assert api.results == [] and [line for _, line, _ in api.visible] == [try_line(sha, "try_paused_1")]
    assert leftover_folders("try_paused_1") == []


def test_rpi5_does_not_take_a_try_and_a_try_for_other_hosts_stays_in_the_queue(data_dir):  # noqa: F811
    sha = hashlib.sha256(PROBE).hexdigest()
    for host, hosts in (("rpi5", "any"), ("rpi5", "rpi5"), ("vps", "rfoxstaging")):
        api = TryApi(host=host)
        api.kv[f"voynich/scratch/{sha}"] = PROBE
        api.visible.append(("t0", try_line(sha, hosts=hosts), "urgent"))
        api.add("jadro: --unit states64 --lang ofr")
        r, procs = runner(api, slots=1)
        r.round()
        assert r.running.keys() == {"jadro_states64_ofr"} and [t for _, _, t in api.visible] == ["urgent"], (host, hosts)


def test_a_waiting_try_makes_room_but_not_for_another_host(data_dir):  # noqa: F811
    sha = hashlib.sha256(PROBE).hexdigest()
    for hosts, yields in (("any", True), ("rfoxstaging", False)):
        api = TryApi(host="vps")
        api.add("jadro: --unit states64 --lang ofr")
        r, procs = runner(api, slots=1)
        r.kill = lambda pid, signum: None
        r.round()
        api.visible.append(("t0", try_line(sha, hosts=hosts), "urgent"))
        r.round()
        assert r.running["jadro_states64_ofr"].stopping is yields and [t for _, _, t in api.visible] == ["urgent"]


def test_collect_results_saves_a_try_output_without_a_checkpoint(tmp_path):
    class Results(Uploaded):
        def results(self):
            return [("v1", {"name": "try_probe_1", "line": "try: x", "host": "vps", "time": "t", "status": "exit code 0 on vps\nhello"})]

        def results_done(self, receipts):
            self.queued.append(receipts)

    api = Results()
    verdicts = lamac_api.collect_results(api, tmp_path / "checkpoints")
    assert (tmp_path / "try" / "try_probe_1.txt").read_text() == "exit code 0 on vps\nhello"
    assert verdicts["try_probe_1"].endswith("acked") and api.queued == [["v1"]]
    assert json.loads((tmp_path / "results_log.jsonl").read_text())["name"] == "try_probe_1"


def test_collect_results_keeps_an_existing_try_output_over_a_refusal(tmp_path):
    refused = "REFUSED on vps: script abc is not in the store (its TTL ran out?)"

    class Results(Uploaded):
        def results(self):
            return [
                ("v1", {"name": "try_probe_1", "line": "try: x", "host": "vps", "time": "t", "status": refused}),
                ("v2", {"name": "try_probe_2", "line": "try: y", "host": "vps", "time": "t", "status": refused}),
            ]

        def results_done(self, receipts):
            self.queued.append(receipts)

    (tmp_path / "try").mkdir()
    (tmp_path / "try" / "try_probe_1.txt").write_text("exit code 0 on vps\nhello")
    api = Results()
    verdicts = lamac_api.collect_results(api, tmp_path / "checkpoints")
    assert (tmp_path / "try" / "try_probe_1.txt").read_text() == "exit code 0 on vps\nhello"
    assert verdicts["try_probe_1"].startswith("REFUSED, kept") and verdicts["try_probe_1"].endswith("acked")
    assert (tmp_path / "try" / "try_probe_2.txt").read_text() == refused
    assert api.queued == [["v1", "v2"]]
    assert len((tmp_path / "results_log.jsonl").read_text().splitlines()) == 2
