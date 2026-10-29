import os
import sys
import json
import shlex
import pytest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
os.environ.setdefault("VOYNICH_OFFLINE", "1")

import lamac_queue as queue  # noqa: E402
import lamac_view  # noqa: E402

CODES = ((["below"], "whole"), ([], "sign"), (["below", "next"], "half1"), (["quarter", "below"], "first2"))


def test_job_name_of_a_shard():
    assert queue.SCRIPTS["f66r_stateful:"] == "lamac_f66r.py"
    assert queue.job_name(shlex.split("f66r_stateful: --ring 2 --shard 7 --shards 625")) == "f66r_k2_c23_7of625"
    assert queue.job_name(shlex.split("f66r_stateful: --ring 4 --shard 0 --shards 90 --tag again")) == "f66r_k4_c23_0of90_again"
    assert queue.job_name(shlex.split("f66r_stateful: --ring 2 --cuts 23+12 --second-turn 5 --shard 1 --shards 3")) == "f66r_k2_c23-12_t5_1of3"
    assert lamac_view.is_job_name("f66r_k2_c23_7of625")


@pytest.mark.integration
def test_a_small_shard_runs_saves_and_resumes(tmp_path, monkeypatch):
    import lamac_f66r

    programs = tmp_path / "f66r_programs_test.jsonl"
    programs.write_text("".join(json.dumps({"path": p, "emit": e}) + "\n" for p, e in CODES))
    checkpoint = tmp_path / "f66r_k4_c23_0of2.json"
    argv = ["lamac_f66r.py", "--ring", "4", "--shard", "0", "--shards", "2", "--programs", str(programs), "--null-wheels", "1", "--null-targets", "1", "--checkpoint", str(checkpoint), "--status-dir", str(tmp_path)]
    monkeypatch.setattr(sys, "argv", argv)
    lamac_f66r.main()

    state = json.loads(checkpoint.read_text())
    assert state["finished"] and state["programs"] == 2
    labels = [(r["mode"], r["label"]) for r in state["records"]]
    assert len(labels) == 2 * (2 * 2 + 1) and len(set(labels)) == len(labels)
    assert all(r["configs_tried"] == 2 * len(lamac_f66r.sw.rules_for(r["mode"])) * 68 for r in state["records"])
    status = (tmp_path / "f66r_k4_c23_0of2.txt").read_text()
    assert lamac_view.PROGRESS.search(status.splitlines()[0])

    before = checkpoint.read_text()
    lamac_f66r.main()
    assert json.loads(checkpoint.read_text())["records"] == json.loads(before)["records"]
