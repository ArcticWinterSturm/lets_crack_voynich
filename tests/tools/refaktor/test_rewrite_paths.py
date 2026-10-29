from pathlib import Path

import pytest
from tools.refaktor import rewrite_paths

MOVES = {
    "scripts/old.py": "scripts/archive/old.py",
    "scripts/pack/a.py": "scripts/archive/pack/a.py",
}


@pytest.fixture
def rewriter(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> rewrite_paths.PathRewriter:
    monkeypatch.setattr(rewrite_paths, "ROOT", tmp_path)
    for new in MOVES.values():
        (tmp_path / new).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / new).write_text("")
    (tmp_path / "docs").mkdir()
    (tmp_path / "scripts/kept.py").write_text("")
    moves = MOVES | rewrite_paths.find_folder_moves(MOVES)
    return rewrite_paths.PathRewriter(moves)


def test_folder_whose_files_all_moved_is_mapped(rewriter: rewrite_paths.PathRewriter) -> None:
    assert rewriter.moves["scripts/pack"] == "scripts/archive/pack"
    assert "scripts" not in rewriter.moves


def test_code_spans_and_fenced_blocks_are_rewritten(rewriter: rewrite_paths.PathRewriter) -> None:
    text = "Run `python3 ../scripts/old.py > x` and `scripts/old.pyc`.\n```\nscripts/pack/a.py\n```\nscripts/old.py\n"
    rewritten, changes = rewriter.rewrite("docs/a.md", text)

    assert rewritten == (
        "Run `python3 ../scripts/archive/old.py > x` and `scripts/old.pyc`.\n```\nscripts/archive/pack/a.py\n```\n"
        "scripts/old.py\n"
    )
    assert [change.kind for change in changes] == ["code", "fenced"]
    assert rewriter.count_in_prose(rewritten) == 1


def test_links_keep_their_style(rewriter: rewrite_paths.PathRewriter) -> None:
    text = "[root](scripts/old.py#x) [relative](../scripts/pack/) [kept](../scripts/kept.py) [web](https://a/scripts/old.py)"
    rewritten, _ = rewriter.rewrite("docs/a.md", text)

    assert rewritten == (
        "[root](scripts/archive/old.py#x) [relative](../scripts/archive/pack/) [kept](../scripts/kept.py) "
        "[web](https://a/scripts/old.py)"
    )


def test_toml_strings_are_rewritten(rewriter: rewrite_paths.PathRewriter) -> None:
    rewritten, changes = rewriter.rewrite("docs/a.toml", 'readers = ["scripts/old.py", "scripts/old_two.py"]')

    assert rewritten == 'readers = ["scripts/archive/old.py", "scripts/old_two.py"]'
    assert len(changes) == 1
