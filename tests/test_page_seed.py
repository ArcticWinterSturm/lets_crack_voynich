"""
The draws of a page do not depend on the text of another page (page_seed). The analyses run twice, once on the
text as it is and once with the last three paragraph lines of f49v taken out (corpus.tokens patched), with smaller draws;
everything they print about the other pages alone must be the same character for character. The old code (one
stream through all pages) fails these tests for q_origin, quarter_automaton and marker_position.
"""

import io
import re
import functools
import contextlib

import pytest

import corpus
import page_seed
import page_readings

CHANGED = "f49v"
KEPT = [p for p in page_seed.FIVE if p != CHANGED]


@pytest.fixture(autouse=True)
def zl_after():
    yield
    corpus.use_reading("zl")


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


def test_seed_is_a_pure_function_of_its_parts():
    assert page_seed.seed_of(13, "f85r2", "check") == page_seed.seed_of(13, "f85r2", "check")
    seeds = {page_seed.seed_of(13, p, purpose) for p in page_seed.FIVE + ("five",) for purpose in ("check", "null")}
    assert len(seeds) == 12
    assert page_seed.seed_of(13, "f8", "5r2") != page_seed.seed_of(13, "f85r2")
    a, b = page_seed.rng(13, "f58r", "null"), page_seed.rng(13, "f58r", "null")
    assert [a.random() for _ in range(5)] == [b.random() for _ in range(5)]
    assert page_seed.np_rng(1, "x").integers(1 << 30) == page_seed.np_rng(1, "x").integers(1 << 30)


def test_scope_names():
    assert page_seed.scope("f66r") == "f66r"
    assert page_seed.scope(("f66r",)) == "f66r"
    assert page_seed.scope(("f85r2", "f85r1", "f58r", "f49v", "f66r")) == "five"
    assert page_seed.scope(("f66r", "f49v")) == "f66r+f49v"


def test_his_reading_changes_the_text_of_the_read_pages_only():
    def words(reading):
        corpus.use_reading(reading)
        return {p: [t.written for t in corpus.tokens() if t.page == p] for p in page_seed.FIVE}

    zl, rf = words("zl"), words("remotefox")
    assert all(zl[p] != rf[p] for p in page_readings.READ_BY_REMOTEFOX)
    assert all(zl[p] == rf[p] for p in page_seed.FIVE if p not in page_readings.READ_BY_REMOTEFOX)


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
def test_q_origin_pages_do_not_feel_the_other_pages(monkeypatch):
    import q_origin as q

    monkeypatch.setattr(q, "SEEDS", 2)
    monkeypatch.setattr(q, "PERMS", 20)
    whole, cut = printed(q.main, False), printed(q.main, True)

    def block(text, page):
        return text.split(f"=== {page}:")[1].split("===")[0]

    for page in KEPT:
        assert block(whole, page) == block(cut, page), page
        assert lines_of(whole.split("SUMMARY")[1], page) == lines_of(cut.split("SUMMARY")[1], page), page
    assert block(whole, CHANGED) != block(cut, CHANGED)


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
