import sys
import json
import shlex
import pytest
import box.job
import lamac_queue
from pathlib import Path
from collections import Counter
from bruteforcers.label_readback import label_readback as lr

from box.wheel import readback


def test_first_glyph_takes_ch_sh_and_numbered_signs_whole():
    assert lr.first_glyph("okedy") == "o"
    assert lr.first_glyph("chody") == "ch"
    assert lr.first_glyph("sheody") == "sh"
    assert lr.first_glyph("@169;dy") == "@169;"


def test_every_job_line_runs_label_readback_under_its_own_name():
    lines = (Path(__file__).resolve().parents[1] / "data" / "label_readback_jobs.txt").read_text().splitlines()
    names = []
    searches = Counter()
    for line in lines:
        job = shlex.split(line)
        assert lamac_queue.SCRIPTS[job[0]] == "bruteforcers/label_readback/label_readback.py" and job[1] == "run"
        names.append(lamac_queue.job_name(job))
        assert names[-1] == job[job.index("--job") + 1]
        key = (job[job.index("--hands") + 1], job[job.index("--texts") + 1])
        searches.update((key, search) for search in job[job.index("--searches") + 1 : job.index("--job")])
    planned = Counter(((hand, text), search) for hand in lr.HANDS for text, plan in lr.NULL_PLAN.items() for search in ["real"] + [f"{family}:{k}" for family, draws in plan for k in range(1, draws + 1)])
    assert len(lines) == 66 and len(set(names)) == len(names) and searches == planned


@pytest.mark.integration
def test_label_pages_are_lines_of_one_word_with_the_first_glyph_as_the_sign():
    pages = lr.label_pages("rest", ("2",), 40)
    page = pages["2"]
    assert page.size == 40 and all(len(line) == 1 for line in page.lines)
    assert page.blocks == [[k, k] for k in range(40)] and len(page.row_sign) == 40
    whole = lr.label_pages("whole", ("2",), 40)["2"]
    assert any(len(readback.Page.canonical(a)) > len(readback.Page.canonical(b)) for a, b in zip(whole.words, page.words))


class Store:
    host = "test"

    def __init__(self) -> None:
        self.checkpoints: dict[str, bytes] = {}
        self.statuses: dict[str, str] = {}

    def inflight_record(self, job: str) -> None:
        return None

    def checkpoint_finished(self, job: str) -> bool:
        return False

    def put_checkpoint_bytes(self, job: str, data: bytes) -> None:
        self.checkpoints[job] = data

    def put_status(self, job: str, text: str) -> None:
        self.statuses[job] = text


@pytest.mark.integration
def test_run_as_the_runner_launches_it_saves_and_pushes_the_finished_checkpoint(tmp_path, monkeypatch):
    """26 Oct 2026: the hand 1 pieces fell into the DLQ on save() without push; the run path had not been tried."""
    line = (Path(__file__).resolve().parents[1] / "data" / "label_readback_jobs.txt").read_text().splitlines()[0]
    job = shlex.split(line)
    name = lamac_queue.job_name(job)
    store = Store()
    monkeypatch.setattr(box.job, "remote_store", lambda: store)
    monkeypatch.setattr(readback, "BATCHES", readback.BATCHES[:1])
    monkeypatch.setattr(readback, "MACHINES", readback.MACHINES[: len(readback.MEMBERS)])
    for constant, value in (("LANG_LETTERS", 2000), ("LANG_MIN_LETTERS", 2000), ("LANG_CHARACTERS", 20_000), ("LANG_TOP", 2)):
        monkeypatch.setattr(readback, constant, value)
    monkeypatch.setattr(sys, "argv", ["label_readback.py", *job[1:], "--checkpoint", f"checkpoints/{name}.json"])
    monkeypatch.chdir(tmp_path)
    lr.main()
    local = json.loads((tmp_path / "checkpoints" / f"{name}.json").read_text())
    assert local["finished"] and local["hand"] == "1" and set(local["searches"]) == {"real", "wheel:1", "wheel:2"}
    assert json.loads(store.checkpoints[name]) == local and "done" in store.statuses[name]


def test_fros_readings_match_the_table():
    table = Path(__file__).resolve().parents[1] / "data" / "fRos_remotefox_readings.tsv"
    assert lr.fros_readings_of(table) == lr.FROS_READINGS


def test_map_page_takes_his_readings_in_place_of_zl():
    page = lr.label_pages("whole", (lr.MAP,), None)[lr.MAP]
    written = [next(iter(line[0])) for line in page.lines]
    flat = ["".join(w) for w in written]
    assert page.size >= lr.MIN_LABELS
    assert any(w.startswith("dds") for w in flat) and not any(w.startswith("dsschx") for w in flat)
    assert any(w.startswith("darsh") or w.startswith("daresh") or w.startswith("dardesh") for w in flat) or any("dar" in w and "sh" not in w for w in flat)
