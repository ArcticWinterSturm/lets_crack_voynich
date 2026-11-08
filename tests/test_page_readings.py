import re
import inspect
from dataclasses import astuple

import pytest

import corpus
import page_readings as pr
import reading_templates as rt
from q_marker import tokenize
from canon_alphabet import unit_readings

UNREAD = [p for p in pr.TEMPLATE_PAGES if not pr.is_read(p)]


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


@pytest.mark.parametrize("page", pr.TEMPLATE_PAGES)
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


@pytest.mark.parametrize("page", pr.TEMPLATE_PAGES)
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
    differs = {a.locus: (a.zl_text(), b.zl_text()) for a, b in zip(zl, his) if a.kind != "P" and a.zl_text() != b.zl_text()}
    assert differs == {"f49v.35": ("@192;", "r"), "f49v.41": ("@140;", "o")}


def test_the_notation():
    word = pr.parse_word
    assert word("ch").variants == ("ch",)
    assert word("ee").units() == [(("e",),), (("e",),)]
    assert word("ksho").eva == "ksho"
    assert word("ckhy").eva == "ckhy"
    assert word("cth").eva == "cth"
    assert word("ctchy").eva == "ctchy"
    assert word("schoctsh").eva == "schoctsh"
    assert word("q{sa|so|a}k").variants == ("qsak", "qsok", "qak")
    assert word("k{a|ch}ody").variants == ("kaody", "kchody")
    assert word("{sh|ch}{ckh|cth}").variants == ("shckh", "shcth", "chckh", "chcth")
    assert word("x{a|nic}").variants == ("xa", "x")
    assert word("(243)").eva == "@243;"
    assert word("_o").eva == "?o"
    assert word("dain?").uncertain and word("dain?").eva == "dain"
    for wrong in ("co", "ho", "kh", "c{h|o}", "{ee"):
        with pytest.raises(ValueError):
            word(wrong)


@pytest.mark.parametrize("old, new", [("{ee}", "ch"), ("{e[s|r|d]e}", "sh"), ("{kee|eke|eek}", "ckh"), ("{eet|tee|ete}", "cth"), ("{et|tee|ete|eet}", "ct"), ("{fee|efe|eef|_}", "cfh")])
def test_the_bench_forms_before_8_nov_are_refused(old, new):
    """RemoteFox 8 Nov 2026: the benches are written as the signs (ch, sh, cth ...), the braced forms were October's hypothesis."""
    for unsure in ("zl", *pr.UNSURE):
        with pytest.raises(ValueError, match=f"write {new}$"):
            pr.parse_word(f"o{old}y", unsure)
        with pytest.raises(ValueError, match=f"write {new}$"):
            pr.parse_word(f"o{{a|{old}}}y", unsure)


def test_a_file_with_an_old_bench_form_is_refused():
    page = pr.READ_BY_REMOTEFOX[0]
    text = (pr.READINGS_DIR / f"{page}.txt").read_text(encoding="utf-8")
    first = next(line for line in text.splitlines() if "\t" in line and not line.startswith("#"))
    locus, body = first.split("\t")[:2]
    old = text.replace(first, f"{locus}\t{{ee}}{body}", 1)
    with pytest.raises(ValueError, match=f"^{re.escape(locus)}: .*write ch$"):
        pr.parse_page(page, old, pr.zl_kinds(page), "defined")


def test_an_underscore_in_braces_on_his_page_defined_or_wildcard():
    """
    RemoteFox 2 Nov 2026: "jeden zesraný znak, nebo typo, nebo dva slité znaky", "prvně bych to zkoušel na
    definovaných": defined (the default) drops the alternatives with `_` where the braces hold another; wildcard
    reads every `_` in braces as nothing to two unknown units. Outside braces, and in a ZL template, `_` is ZL's one
    unread glyph.
    """
    assert pr.parse_word("x{i|_}m").variants == ("xim", "x?m")
    assert pr.parse_word("x{i|_}m", "defined").variants == ("xim",)
    assert pr.parse_word("x{i|_}m", "wildcard").variants == ("xim", "x?m", "xm", "x??m")
    assert pr.parse_word("x{_|__}m", "defined").variants == ("x?m", "x??m")
    assert pr.parse_word("_o", "wildcard").variants == ("?o",)

    def word(page, locus, part, unsure):
        line = next(x for x in pr.load(page, "remotefox", unsure) if x.locus == locus)
        return next(w for w in line.words if part in w.written)

    assert word("f58r", "f58r.4", "olala{i|_}m", "defined").variants == ("sholalaim",)
    assert word("f58r", "f58r.24", "{_|k|el|ol}", "defined").variants == ("takain", "taelain", "taolain")
    assert word("f85r1", "f85r1.12", "a{i|_}m", "defined").variants == ("aim",)
    assert word("f58r", "f58r.4", "olala{i|_}m", "wildcard").variants == ("sholalaim", "sholala?m", "sholalam", "sholala??m")
    assert word("f58r", "f58r.24", "{_|k|el|ol}", "wildcard").variants == ("ta?ain", "taain", "ta??ain", "takain", "taelain", "taolain")
    assert word("f85r1", "f85r1.12", "a{i|_}m", "wildcard").variants == ("aim", "a?m", "am", "a??m")
    with pytest.raises(ValueError):
        pr.load("f58r", "remotefox", "joker")


def test_separators_of_a_line():
    words, spaces = pr.parse_line("qokeol,chokeeody otol / dy")
    assert [w.eva for w in words] == ["qokeol", "chokeeody", "otol", "dy"]
    assert spaces == ("|", ",", " ", "/", "|")
    assert pr.ReadLine("f.1", "P", words, spaces, "").zl_text() == "qokeol,chokeeody.otol<->dy"


@pytest.mark.skipif("bench_e" not in inspect.signature(unit_readings).parameters, reason="the canon has no bench switch")
def test_the_bench_switch_of_the_canon_passes_through():
    assert pr.parse_word("cho").units(ch_bench=True, bench_e=True)[0] == (("e", "e"), ("e",))
    assert pr.parse_word("eeo").units(ch_bench=True, bench_e=True)[0] == (("e",),)
    assert pr.parse_word("cho").units()[0] == (("ch",),)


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


@pytest.mark.parametrize("page", pr.READ_BY_REMOTEFOX)
def test_the_bundle_for_the_pool_holds_the_current_reading(page):
    """Fails after he edits a reading or a page is added: regenerate with page_readings.py bundle."""
    assert pr.read_text(page) == (pr.READINGS_DIR / f"{page}.txt").read_text(encoding="utf-8")


def test_where_remotefox_is_not_the_bundle_is_read(monkeypatch, tmp_path):
    page = pr.READ_BY_REMOTEFOX[0]
    here = pr.load(page)
    monkeypatch.setattr(pr, "READINGS_DIR", tmp_path)
    assert pr.load(page) == here


def test_a_stale_bundle_is_an_error(monkeypatch):
    page = pr.READ_BY_REMOTEFOX[0]
    monkeypatch.setattr(pr, "bundled", lambda: {page: {"sha256": "0" * 64, "text": ""}})
    with pytest.raises(ValueError, match="regenerate"):
        pr.load(page)
