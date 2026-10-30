import sys
import shlex
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import lamac_queue as queue  # noqa: E402
import lamac_verdict as verdict  # noqa: E402
import hruba_family_verdict as family_verdict  # noqa: E402


@pytest.mark.parametrize("family", ["page", "prevword_k0", "prevword_k1", "prevword_km1", "prevword_k0_rev", "prevword_km1_rev"])
@pytest.mark.parametrize("test", ["read", "perm"])
@pytest.mark.parametrize("plant", [None, family_verdict.PLANT_A])
def test_every_job_line_parses_as_its_family_and_names_its_job(monkeypatch, family, test, plant):
    if family == "page" and test == "perm":
        return
    line = family_verdict.job_line(test, "A" if test == "read" else "B", family, "latin", "plantA" if plant else "00", [family_verdict.PLANT_K3], plant)
    args = shlex.split(line)
    monkeypatch.setattr(sys, "argv", ["lamac_verdict.py", *args[1:]])
    own, hruba_args = verdict.parse_args()
    assert own.test == test and own.program == [family_verdict.PLANT_K3]
    assert hruba_args.plant == plant and hruba_args.sample == 18 and hruba_args.cap == 1
    assert hruba_args.turns == ("coverage" if family == "page" else "prevword")
    assert hruba_args.direction == (-1 if family.endswith("_rev") else 1)
    assert queue.job_name(args) == own.job


def test_perm_refuses_the_coverage_turns(monkeypatch):
    line = family_verdict.job_line("perm", "B", "page", "latin", "00", [family_verdict.PLANT_K3], None)
    monkeypatch.setattr(sys, "argv", ["lamac_verdict.py", *shlex.split(line)[1:]])
    with pytest.raises(SystemExit):
        verdict.parse_args()


def test_the_gain_verdict_names_its_jobs_apart_from_the_morning(monkeypatch):
    line = family_verdict.job_line("perm", "B", "prevword_km1", "latin", "p0", [family_verdict.PLANT_K3], None, "verdictg")
    args = shlex.split(line)
    monkeypatch.setattr(sys, "argv", ["lamac_verdict.py", *args[1:]])
    own, _ = verdict.parse_args()
    assert own.job == queue.job_name(args) == "verdictg_B_prevword_km1_latin_p0"


def test_the_progress_head_is_read_by_the_pool_view_and_ends_at_100(monkeypatch):
    import lamac_view

    heads = []
    monkeypatch.setattr(verdict.lamac, "put_status", lambda name, text, status_dir, force=False: heads.append(text))
    progress = verdict.Progress("verdictg_A_page_latin_00", "verdict-read", 1)
    progress.total = 4
    progress.step, progress.what = 1, "k2 · proj_below + facing twin whole"
    progress.put(force=True)
    progress.advance()
    progress.finish()
    found = [lamac_view.PROGRESS.search(h) for h in heads]
    assert all(found)
    assert [m.group(5) for m in found] == ["0", "25", "100"]
    assert found[1].group(4) == "k2 · proj_below + facing twin whole"
