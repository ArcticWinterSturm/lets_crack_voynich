import os
from pathlib import Path

import sh
import pytest
from tools.refaktor import data_move

MANIFEST = """
[[soubor]]
jmeno = "a_run.txt"
cil = "results/2026-10-01_a/"
git = "ano"

[[soubor]]
jmeno = "big_run.txt"
cil = "results/2026-10-02_big/"
git = "ne"

[[soubor]]
jmeno = "u_run.txt"
cil = "results/2026-10-01_a/"
git = "ano"

[[soubor]]
jmeno = "v_run.txt"
cil = "results/2026-10-03_v/"
git = "ne"

[[soubor]]
jmeno = "rows.jsonl"
cil = "zustava"
git = "ne"

[[soubor]]
jmeno = "inflight_0546.txt"
cil = "zahodit"
git = "ne"

[[slozka]]
jmeno = "f/"
cil = "results/2026-10-04_f/"
git = "ano"
"""
TRACKED = {"a_run.txt": "a", "big_run.txt": "big", "rows.jsonl": "rows", "f/x.txt": "x"}
UNTRACKED = {"u_run.txt": "u", "v_run.txt": "v", "inflight_0546.txt": "junk", "f/y.txt": "y"}


def use_tree(monkeypatch: pytest.MonkeyPatch, root: Path) -> None:
    monkeypatch.setattr(data_move, "ROOT", root)
    monkeypatch.setattr(data_move, "MANIFEST", root / "manifest.toml")
    monkeypatch.setattr(data_move, "MOVES", root / "moves.tsv")


def make_checkouts(tmp_path: Path) -> tuple[Path, Path, sh.Command]:
    """A main checkout with tracked and untracked data, a worktree linking the untracked files as wt.py does."""
    main, worktree = tmp_path / "main", tmp_path / "worktree"
    (main / "data/f").mkdir(parents=True)
    for name, text in TRACKED.items():
        (main / "data" / name).write_text(text)
    (main / "manifest.toml").write_text(MANIFEST)
    git = sh.git.bake("--no-pager", "-C", main, _tty_out=False)
    git.init("-q", "-b", "main")
    git.config("user.email", "t@t")
    git.config("user.name", "t")
    git.add(".")
    git.commit("-qm", "init")
    for name, text in UNTRACKED.items():
        (main / "data" / name).write_text(text)
    git.worktree.add("-q", worktree, "-b", "move", "main")
    for name in UNTRACKED:
        os.symlink(main / "data" / name, worktree / "data" / name)
    return main, worktree, git


def move_and_commit(manifest: dict, main: Path, worktree: Path) -> None:
    moves = data_move.plan_moves(manifest, main)
    data_move.write_plan(moves, data_move.list_junk(manifest))
    data_move.move_in_branch(moves, data_move.list_junk(manifest), main)
    data_move.take_out_of_git(manifest, main)
    in_worktree = sh.git.bake("--no-pager", "-C", worktree, _tty_out=False)
    in_worktree.add("moves.tsv")
    in_worktree.commit("-qm", "move")


def test_branch_then_merge_then_main_puts_every_file_in_place(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    main, worktree, git = make_checkouts(tmp_path)
    use_tree(monkeypatch, worktree)
    manifest = data_move.tomllib.loads(MANIFEST)
    move_and_commit(manifest, main, worktree)

    assert not (worktree / "data/results/2026-10-01_a/u_run.txt").is_symlink()
    assert (worktree / "data/results/2026-10-03_v/v_run.txt").is_symlink()
    assert (worktree / "data/results/2026-10-02_big/.gitignore").read_text().startswith("*\n")

    before = git("rev-parse", "main").strip()
    git.merge("-q", "--no-ff", "-m", "merge", "move")
    assert not (main / "data/big_run.txt").exists()
    assert not (main / "data/rows.jsonl").exists()

    use_tree(monkeypatch, main)
    junk = data_move.list_junk(manifest)
    data_move.move_in_main(data_move.read_plan(), data_move.folders_moved(manifest), junk, before, apply=True)

    data = main / "data"
    assert (data / "results/2026-10-01_a/a_run.txt").read_text() == "a"
    assert (data / "results/2026-10-01_a/u_run.txt").read_text() == "u"
    assert (data / "results/2026-10-02_big/big_run.txt").read_text() == "big"
    assert (data / "results/2026-10-03_v/v_run.txt").read_text() == "v"
    assert (data / "results/2026-10-04_f/x.txt").read_text() == "x"
    assert (data / "results/2026-10-04_f/y.txt").read_text() == "y"
    assert (data / "rows.jsonl").read_text() == "rows"
    assert sorted(path.name for path in data.iterdir()) == ["results", "rows.jsonl"]
    assert git("status", "--porcelain").strip() == "?? data/rows.jsonl"


def test_replan_moves_files_from_the_previous_map_to_the_new_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    main, worktree, _ = make_checkouts(tmp_path)
    use_tree(monkeypatch, worktree)
    move_and_commit(data_move.tomllib.loads(MANIFEST), main, worktree)

    changed = MANIFEST.replace(
        'jmeno = "a_run.txt"\ncil = "results/2026-10-01_a/"', 'jmeno = "a_run.txt"\ncil = "zustava"'
    )
    manifest = data_move.tomllib.loads(changed.replace("results/2026-10-02_big/", "results/2026-10-05_big/"))
    data_move.replan_in_branch(data_move.previous_plan(), data_move.plan_moves(manifest, main), tmp_path / "t.tsv")

    assert (worktree / "data/a_run.txt").read_text() == "a"
    assert (worktree / "data/results/2026-10-05_big/big_run.txt").read_text() == "big"
    assert not (worktree / "data/results/2026-10-02_big").exists()
    assert (tmp_path / "t.tsv").read_text() == (
        "data/results/2026-10-01_a/a_run.txt\tdata/a_run.txt\n"
        "data/results/2026-10-02_big/big_run.txt\tdata/results/2026-10-05_big/big_run.txt\n"
    )
