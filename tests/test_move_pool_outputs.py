import os
import sys
import subprocess
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import lamac_api
import pool_outputs
import verify_collect
import move_pool_outputs as mpo

TRACKED = ("lamac_sito_plant_run.txt", "lamac_ramstav_check_run.txt", "notes.md")
UNTRACKED_POOL = ("lamac_sito_0of4_ofr_run.txt", "lamac_sito_0of4_ofr.err", "lamac_queue_vps.log", "lamac_pull.log", "collect_1027_1006.txt")
UNTRACKED_LOCAL = ("word_link_bound_run.txt", "geo_readback2_floor.err", "collect_1722_p2v2.lst", "add_l2u3_0002.txt")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    data = root / "data"
    (data / "checkpoints").mkdir(parents=True)
    (data / "checkpoints" / "lamac_x_run.txt").write_text("not at the top")
    for name in (*TRACKED, *UNTRACKED_POOL, *UNTRACKED_LOCAL):
        (data / name).write_text(name)
    git(root, "init", "-q")
    git(root, "add", *(f"data/{name}" for name in TRACKED))
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "tracked")
    return root


def run(data: Path, *args: str, monkeypatch) -> None:
    monkeypatch.setattr(sys, "argv", ["move_pool_outputs.py", "--data", str(data), *args])
    mpo.main()


def test_dry_run_moves_nothing(repo, monkeypatch, capsys):
    data = repo / "data"
    run(data, monkeypatch=monkeypatch)
    assert "dry run: 5 files would move" in capsys.readouterr().out
    assert not (data / "pool").exists() and all((data / name).exists() for name in UNTRACKED_POOL)


def test_apply_moves_the_untracked_pool_outputs_only_and_again_nothing(repo, monkeypatch, capsys):
    data = repo / "data"
    run(data, "--apply", monkeypatch=monkeypatch)
    assert sorted(os.listdir(data / "pool")) == sorted(UNTRACKED_POOL)
    assert all((data / name).exists() for name in (*TRACKED, *UNTRACKED_LOCAL))
    assert (data / "checkpoints" / "lamac_x_run.txt").exists()
    assert git(repo, "status", "--porcelain", "--untracked-files=no") == ""
    assert git(repo, "ls-files", "data/pool") == ""
    assert "data/pool/" in git(repo, "ls-files", "--others", "--exclude-standard", "--directory", "data/").splitlines()

    run(data, "--apply", monkeypatch=monkeypatch)
    assert "moved 0 files" in capsys.readouterr().out.splitlines()[-1]


def test_a_name_already_in_the_pool_moves_nothing(repo):
    data = repo / "data"
    (data / "pool").mkdir()
    (data / "pool" / "lamac_sito_0of4_ofr.err").write_text("newer")
    with pytest.raises(ValueError, match="1 names are in"):
        mpo.plan_moves(data)
    assert all((data / name).exists() for name in UNTRACKED_POOL)


def test_a_tracked_file_in_the_pool_is_refused(repo):
    (repo / "data" / "pool").mkdir()
    (repo / "data" / "pool" / "lamac_a_run.txt").write_text("x")
    git(repo, "add", "data/pool/lamac_a_run.txt")
    with pytest.raises(ValueError, match="tracked files"):
        mpo.plan_moves(repo / "data")


def test_symlinks_of_a_worktree_are_refused(repo, tmp_path):
    worktree = tmp_path / "worktree"
    worktree.mkdir()
    (worktree / "lamac_sito_0of4_ofr_run.txt").symlink_to(repo / "data" / "lamac_sito_0of4_ofr_run.txt")
    subprocess.run(["git", "init", "-q", str(worktree)], check=True)
    with pytest.raises(ValueError, match="symlinks"):
        mpo.plan_moves(worktree)


def test_find_and_glob_take_the_pool_first_then_the_old_place(tmp_path):
    (tmp_path / "pool").mkdir()
    (tmp_path / "lamac_a_run.txt").write_text("old")
    (tmp_path / "lamac_b_run.txt").write_text("old")
    (tmp_path / "pool" / "lamac_b_run.txt").write_text("new")
    (tmp_path / "pool" / "lamac_c_run.txt").write_text("new")
    assert pool_outputs.find("lamac_a_run.txt", tmp_path) == tmp_path / "lamac_a_run.txt"
    assert pool_outputs.find("lamac_b_run.txt", tmp_path) == tmp_path / "pool" / "lamac_b_run.txt"
    assert pool_outputs.find("lamac_d_run.txt", tmp_path) == tmp_path / "pool" / "lamac_d_run.txt"
    assert [p.read_text() for p in pool_outputs.glob("lamac_*_run.txt", tmp_path)] == ["old", "new", "new"]


def test_collect_output_is_saved_in_the_pool_and_verify_collect_finds_a_bare_name(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    path = lamac_api.save_collect_output(["hruba_0of100_x: saved 5 records, acked"])
    assert path.parent == pool_outputs.POOL and path.name.startswith("collect_")
    lamac_api.save_collect_output(["try_x: output saved to try/try_x.txt, acked"])
    assert len(path.read_text().splitlines()) == 2

    monkeypatch.setattr(sys, "argv", ["verify_collect.py", path.name])
    assert verify_collect.main()
    assert "skipped (not sieve_pool jobs): 1 ['hruba_0of100_x']" in capsys.readouterr().out
