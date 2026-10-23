import re
import inspect
from dataclasses import astuple

import pytest

import corpus
import page_readings as pr
import reading_templates as rt
from q_marker import tokenize
from canon_alphabet import unit_readings

UNREAD = [p for p in pr.FIVE_PAGES if not pr.is_read(p)]


@pytest.fixture
def zl_reading():
    yield
    corpus.use_reading("zl")


def zl_words(page):
    """Every ZL word of the page by locus, as corpus and the templates cut it (first alternative, ch' read as sh)."""
    out = {}
    for name, _, _, text in rt.read_pages({page})[page]:
        text = re.sub(r"@(\d+);", r"%\1%", re.sub(r"<![^>]*>", "", text))
        out[name] = [re.sub(r"%(\d+)%", r"@\1;", w) for w in tokenize(text.replace("ch'", "sh"))]
    return out


@pytest.mark.parametrize("page", UNREAD)
def test_a_page_he_has_not_read_is_still_the_fresh_template(page):
    """When he fills a template this fails: add the page to page_readings.READ_BY_REMOTEFOX."""
    fresh = rt.HEADER.format(page=page, scan=rt.scan_line(page)) + "\n" + pr.zl_template(page)
    assert (pr.READINGS_DIR / f"{page}.txt").read_text(encoding="utf-8") == fresh


@pytest.mark.parametrize("page", pr.FIVE_PAGES)
def test_the_zl_rendering_reads_back_to_the_units_of_zl_word_by_word(page):
    words = zl_words(page)
    for line in pr.load(page, "zl"):
        zl = words[line.locus]
        assert len(line.words) == len(zl), line.locus
        for mine, theirs in zip(line.words, zl):
            theirs = re.sub(r"\[([^:\]]*)(?::[^\]]*)*\]", r"\1", theirs).replace("'", "")
            assert mine.units() == unit_readings(theirs) or flat(mine.units()) == flat(unit_readings(theirs)), (line.locus, mine.written, theirs)


def flat(units):
    """
    The letters of the canonical reading. The unit cut may differ where the wheel's notation cannot say it: ZL b is
    one unit i n, written in, two; ZL ag is a + m (g is read after the cut), written am, the a family.
    """
    return "".join(g for unit in units for g in unit[0])


@pytest.mark.parametrize("page", pr.FIVE_PAGES)
def test_no_word_is_lost_between_the_file_and_the_loader(page):
    for raw in (pr.READINGS_DIR / f"{page}.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        body = raw.split("\t")[1]
        written = [w for w in re.split(r"[ ,/]+", body.strip()) if w]
        line = next(x for x in pr.load(page, "file") if x.locus == raw.split("\t")[0])
        assert [w.written for w in line.words] == written


def test_f49v_his_reading_against_zl():
    zl, his = pr.load("f49v", "zl"), pr.load("f49v", "remotefox")
    assert [line.locus for line in zl] == [line.locus for line in his]
    count = lambda lines: sum(len(line.words) for line in lines if line.kind == "P")
    assert (count(zl), count(his)) == (143, 132)
    assert [a.zl_text() for a in zl if a.kind != "P"] == [b.zl_text() for b in his if b.kind != "P"]


def test_the_notation():
    word = pr.parse_word
    assert word("{ee}").variants == ("ch",)
    assert word("ee").units() == [(("e",),), (("e",),)]
    assert word("k{e[s|r|d]e}o").eva == "ksho"
    assert word("{kee|eke|eek}y").eva == "ckhy"
    assert word("{tee|ete|eet}").eva == "cth"
    assert word("{et|tee|ete|eet}").eva == "ct"
    assert word("q{sa|so|a}k").variants == ("qsak", "qsok", "qak")
    assert word("k{a|{ee}}ody").variants == ("kaody", "kchody")
    assert word("x{a|nic}").variants == ("xa", "x")
    assert word("(243)").eva == "@243;"
    assert word("_o").eva == "?o"
    assert word("dain?").uncertain and word("dain?").eva == "dain"
    with pytest.raises(ValueError):
        word("cho")
    with pytest.raises(ValueError):
        word("{ee")


def test_separators_of_a_line():
    words, spaces = pr.parse_line("qokeol,{ee}okeeody otol / dy")
    assert [w.eva for w in words] == ["qokeol", "chokeeody", "otol", "dy"]
    assert spaces == ("|", ",", " ", "/", "|")
    assert pr.ReadLine("f.1", "P", words, spaces, "").zl_text() == "qokeol,chokeeody.otol<->dy"


@pytest.mark.skipif("bench_e" not in inspect.signature(unit_readings).parameters, reason="the canon has no bench switch")
def test_the_bench_switch_of_the_canon_passes_through():
    assert pr.parse_word("{ee}o").units(bench_e=True)[0] == (("e", "e"), ("e",))
    assert pr.parse_word("eeo").units(bench_e=True)[0] == (("e",),)


def test_corpus_takes_his_pages_and_keeps_every_other_row(zl_reading):
    table = corpus.tokens()
    assert corpus.reading_from_argv(["x", "--reading", "remotefox", "y"]) == "remotefox"
    mine = corpus.tokens()
    pages = set(pr.READ_BY_REMOTEFOX)
    assert [astuple(t) for t in table if t.page not in pages] == [astuple(t) for t in mine if t.page not in pages]
    for page in pages:
        words = [w.eva for line in pr.load(page) for w in line.words]
        assert [re.sub(r"@\d+;", "?", w) for w in words] == [t.written for t in mine if t.page == page]
    corpus.use_reading("zl")
    assert corpus.tokens() == table


def test_reading_from_argv_takes_the_option_out():
    argv = ["script.py", "--part", "a", "--reading=zl"]
    assert corpus.reading_from_argv(argv) == "zl"
    assert argv == ["script.py", "--part", "a"]
    with pytest.raises(ValueError):
        corpus.reading_from_argv(["s", "--reading", "eva"])
