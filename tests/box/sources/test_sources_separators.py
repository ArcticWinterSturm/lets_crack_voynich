"""
The separator in front of every word of box.sources (manuscript.py, Separators) and the divisions of a line at its
uncertain spaces: his reading against page_readings.parse_line, ZL against corpus, f66r from paper, his places
with a comma (RemoteFox 8 Nov 2026: "ty mezery jsou ve voynichu dost .. ambigious").
"""

import corpus
import pytest
import page_readings
from collections import Counter

from box import sources
from box.sources import paths
from box.sources import manuscript

KINDS = "PLCR"


@pytest.fixture(scope="module")
def f66r_lines():
    return {line[0].locus: line for line in sources.page("f66r").lines()}


def line_of(lines, locus):
    return [word.written for word in lines[locus]], "".join(word.before for word in lines[locus])


@pytest.mark.parametrize("page", sources.read_pages())
def test_his_separators_are_those_parse_line_gives(page):
    with paths.in_data():
        his = {line.locus: line.spaces[: len(line.words)] for line in page_readings.load(page, "remotefox")}
    lines = sources.page(page, kind=KINDS).lines()
    for line in lines:
        assert tuple(word.before for word in line) == his[line[0].locus]

    assert Counter(word.before for line in lines for word in line) == Counter(space for spaces in his.values() for space in spaces)


def test_under_zl_every_word_has_the_separator_of_its_token():
    with paths.in_data(), manuscript.transcription_corpus("zl"):
        tokens = {(f"{t.page}.{t.locus}", t.place): t for t in corpus.tokens()}
    words = sources.pages("zl", kind=KINDS).words()
    assert len(words) == len(tokens)
    assert all(word.before == manuscript.ZL_SEPARATORS[tokens[(word.locus, word.index + 1)].before] for word in words)
    assert set(Counter(word.before for word in words)) == {"|", " ", ",", "/"}


def test_his_places_with_a_comma(f66r_lines):
    assert line_of(f66r_lines, "f66r.68")[1].startswith("|,")
    assert line_of(f66r_lines, "f66r.68")[0][:2] == ["sair", "ol"]
    assert line_of(f66r_lines, "f66r.74") == (["ydaiin", "shedy", "otchedy", "oteochey", "tolchedy", "lsheody", "qoky", "daiin", "otam"], "|" + " " * 6 + ", ")
    assert line_of(f66r_lines, "f66r.62") == (["ol", "cheeky", "daiir", "chky", "axor", "akar", "sh", "y", "daiin"], "|" + " " * 5 + ",, ")


def test_dolarshydor_is_three_words_in_his_reading(f66r_lines):
    words, separators = line_of(f66r_lines, "f66r.68")
    assert words[-3:] == ["dolar", "shy", "dor"]
    assert separators[-3:] == " ,,"


def test_the_paper_has_the_commas_of_his_reading_and_no_drawing():
    """
    His reading splits dolarshydor of f66r.68 into dolar,shy,dor (9 Nov 2026); the paper keeps one word there.
    """
    paper = sources.f66r.lines("paper")
    his = sources.f66r.lines()
    assert len(paper) == len(his)
    differ = [i for i, (a, b) in enumerate(zip(paper, his)) if [w.before for w in a] != [w.before for w in b]]
    assert [his[i][0].locus for i in differ] == ["f66r.68"]
    befores = Counter(word.before for line in paper for word in line)
    assert befores[","] == 10
    assert Counter(word.before for line in his for word in line)[","] == 12
    assert "/" not in befores


def test_divisions_close_every_uncertain_space_in_turn(f66r_lines):
    divided = [[word.written for word in division] for division in sources.divisions(f66r_lines["f66r.75"])]
    assert divided == [
        ["tcheo", "sheor", "oteody", "lpchees", "ol", "ar", "alkey", "otey", "ltsholy", "shecthy", "rol"],
        ["tcheo", "sheor", "oteody", "lpchees", "olar", "alkey", "otey", "ltsholy", "shecthy", "rol"],
        ["tcheo", "sheor", "oteody", "lpcheesol", "ar", "alkey", "otey", "ltsholy", "shecthy", "rol"],
        ["tcheo", "sheor", "oteody", "lpcheesolar", "alkey", "otey", "ltsholy", "shecthy", "rol"],
    ]
    assert len(list(sources.divisions(f66r_lines["f66r.51"]))) == 1


def test_a_joined_word_reads_as_the_word_written_so(f66r_lines):
    line = f66r_lines["f66r.74"]
    word = sources.joined(line[6:8])
    assert (word.written, word.index, word.before, word.locus) == ("qokydaiin", 6, " ", "f66r.74")
    assert word.units == sources.CANON.units("qokydaiin")
    assert word.variants == ("qokydaiin",)


def test_joined_refuses_a_space(f66r_lines):
    with pytest.raises(ValueError, match="uncertain space"):
        sources.joined(f66r_lines["f66r.74"][5:7])


def test_a_layer_that_drops_or_cuts_says_so():
    plain = Counter(word.before for word in sources.pages("zl").words())
    assert "+" not in plain and "?" not in plain
    for layers in (("noise",), ("careful",)):
        befores = Counter(word.before for word in sources.pages("zl", layers=layers).words())
        assert befores["+"] > 0
        assert set(befores) <= set(sources.SEPARATORS)


def test_a_word_built_without_a_separator_says_so(f66r_lines):
    word = f66r_lines["f66r.74"][0]
    bare = sources.Word(word.written, word.variants, word.page, word.locus, word.kind, word.hand, word.language, word.index, word.uncertain, word.source, word.alphabet)
    assert bare.before == "?"
