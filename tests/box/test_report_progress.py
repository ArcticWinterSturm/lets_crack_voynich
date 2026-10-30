"""box.report.Progress: the head lamac_view reads, the status rate, the checkpoint cadence and SIGTERM."""

import os
import sys
import signal
from pathlib import Path

import pytest
from box import job
from box import report
from pool import lamac_view


@pytest.fixture
def offline(monkeypatch):
    monkeypatch.setattr(job, "_REMOTE", None)
    monkeypatch.setattr(job, "STATUS_AT", {})
    monkeypatch.setattr(job, "PUSHED_AT", {})
    monkeypatch.setattr(job, "STOP_REQUESTED", False)


def test_the_head_is_what_lamac_view_reads(offline, tmp_path):
    progress = report.Progress("try_x_1", total=40, part="sieve", unit="programs", status_dir=tmp_path)
    progress.started -= 120
    progress.advance(10, "k2  below whole", detail="meaning: nothing yet\n")

    text = (tmp_path / "try_x_1.txt").read_text()
    head, detail = text.splitlines()
    found = lamac_view.PROGRESS.search(head)
    assert found.groups()[:5] == ("sieve", "10", "40", "k2 below whole", "25")
    assert float(found.group(6)) == pytest.approx(10 / 120, abs=1e-3) and found.group(7) == "6" and found.group(8) == "2"
    assert detail == "meaning: nothing yet"
    row = lamac_view.Row("try_x_1")
    lamac_view.read_progress(row, text)
    assert (row.pct, row.left, row.sieve_meaning) == (25.0, 6.0, "nothing yet")


def test_status_at_most_once_in_status_every_the_last_forced(offline, tmp_path):
    progress = report.Progress("try_x_2", total=3, status_dir=tmp_path)
    status = tmp_path / "try_x_2.txt"
    progress.advance(1, "first")
    progress.advance(1, "second")
    assert " 1/3 first " in status.read_text()
    progress.finish()
    assert lamac_view.PROGRESS.search(status.read_text()).group(5) == "100" and " 3/3 done " in status.read_text()


def test_resumed_work_counts_in_the_percent_not_in_the_rate(offline, tmp_path):
    progress = report.Progress("try_x_3", total=10, done=8, status_dir=tmp_path)
    progress.put("resumed")
    found = lamac_view.PROGRESS.search((tmp_path / "try_x_3.txt").read_text())
    assert (found.group(2), found.group(5), found.group(6), found.group(7)) == ("8", "80", "0.0000", "?")


def test_step_and_absolute_done(offline, tmp_path):
    progress = report.Progress("try_x_4", total=1000.0, part="solver", unit="moves", status_dir=tmp_path)
    progress.put("latin", done=250.5, step=(2, 7))
    found = lamac_view.PROGRESS.search((tmp_path / "try_x_4.txt").read_text())
    assert found.groups()[:5] == ("solver", "2", "7", "latin", "25")


def test_no_name_writes_nothing(offline, tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(job, "put_status", lambda *a, **k: seen.append(a))
    progress = report.Progress(None, total=2, checkpoint=lambda: seen.append("checkpoint"))
    progress.advance(1, "x")
    progress.finish()
    assert seen == []


def test_part_and_unit_are_one_word():
    with pytest.raises(ValueError):
        report.Progress("try_x", total=1, part="two words")


def test_job_name(monkeypatch):
    assert report.job_name(Path("checkpoints/sieve_pool_l2_cut_c1n8.json")) == "sieve_pool_l2_cut_c1n8"
    monkeypatch.setattr(sys, "argv", ["/tmp/try_probe_20261026T1640_ab12cd.ab/try_probe_20261026T1640_ab12cd.py"])
    assert report.job_name() == "try_probe_20261026T1640_ab12cd"
    monkeypatch.setattr(sys, "argv", ["../scripts/bruteforcers/geo_readback/geo_readback.py"])
    assert report.job_name() is None


def test_checkpoint_at_most_once_a_minute_forced_at_a_phase_end(offline, tmp_path):
    saved = []
    progress = report.Progress("try_x_5", total=4, status_dir=tmp_path, checkpoint=lambda: saved.append(progress.done))
    progress.advance(1, "a")
    progress.advance(1, "b")
    progress.put("phase end", force=True)
    progress.finish()
    assert saved == [1, 2, 4]


def test_sigterm_saves_the_checkpoint_and_exits_stopped(offline, tmp_path):
    saved = []
    before = signal.getsignal(signal.SIGTERM)
    try:
        progress = report.Progress("try_x_6", total=4, status_dir=tmp_path, checkpoint=lambda: saved.append(progress.done))
        progress.advance(1, "a")
        os.kill(os.getpid(), signal.SIGTERM)
        with pytest.raises(SystemExit) as stopped:
            progress.advance(1, "b")
    finally:
        signal.signal(signal.SIGTERM, before)

    assert stopped.value.code == job.STOPPED
    assert saved == [1, 2]
    assert " stopped " in (tmp_path / "try_x_6.txt").read_text()
