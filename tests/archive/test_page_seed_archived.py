"""
The tests of tests/test_page_seed.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import io
import re
import corpus
import pytest
import functools
import page_seed
import contextlib

CHANGED = "f49v"
KEPT = [p for p in page_seed.FIVE if p != CHANGED]


def printed(run, cut: bool) -> str:
    """The stdout of run() on ZL; with cut, the last three paragraph lines of CHANGED are gone."""
    corpus.use_reading("zl")
    with pytest.MonkeyPatch.context() as mp:
        if cut:
            table = corpus.tokens()
            loci = sorted({t.locus for t in table if t.page == CHANGED and t.kind == "P"}, key=lambda x: int(re.sub(r"\D", "", x) or 0))
            gone = set(loci[-3:])
            mp.setattr(corpus, "tokens", functools.lru_cache(lambda: tuple(t for t in table if not (t.page == CHANGED and t.locus in gone))))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            run()
    return out.getvalue()


def lines_of(text: str, page: str) -> list[str]:
    return [ln for ln in text.splitlines() if re.match(rf"\s*{page}\b(?![+])", ln)]


def check_block(text: str, page: str) -> list[str]:
    """marker_position's check of one page: its header line and the indented lines under it."""
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines) if ln.startswith(f"  {page}: "))
    end = next(i for i in range(start + 1, len(lines)) if not lines[i].startswith("    "))
    return lines[start:end]


@pytest.mark.integration
def test_marker_position_pages_do_not_feel_the_other_pages(monkeypatch):
    import metrics
    import marker_position as mp

    monkeypatch.setattr(mp, "PLANT_REPS", 1)
    monkeypatch.setattr(mp.measure, "__defaults__", (6,))
    monkeypatch.setattr(mp, "PAGE_SETS", ((CHANGED,), ("f85r2",)))
    monkeypatch.setattr(metrics, "STACKS", {k: metrics.STACKS[k] for k in ("bucket", "careful")})
    monkeypatch.setattr("sys.argv", ["marker_position.py"])
    whole, cut = printed(mp.main, False), printed(mp.main, True)
    assert lines_of(whole, "f85r2") and lines_of(whole, "f85r2") == lines_of(cut, "f85r2")
    assert check_block(whole, "f85r2") == check_block(cut, "f85r2")
    assert check_block(whole, CHANGED) != check_block(cut, CHANGED)


@pytest.mark.integration
def test_quarter_automaton_local_pages_do_not_feel_the_other_pages(monkeypatch):
    import quarter_automaton as qa

    monkeypatch.setattr(qa, "REPS", 2)
    monkeypatch.setattr(qa, "FORMS", qa.FORMS[:1])
    for f in (qa.null_p, qa.test3, qa.test4):
        monkeypatch.setattr(f, "__defaults__", (20,))
    whole, cut = printed(qa.part_local, False), printed(qa.part_local, True)
    for page in KEPT:
        assert lines_of(whole, page) and lines_of(whole, page) == lines_of(cut, page), page
    assert lines_of(whole, CHANGED) != lines_of(cut, CHANGED)
