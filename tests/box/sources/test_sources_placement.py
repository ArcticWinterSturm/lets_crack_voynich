"""
Where a word of box.sources stands (manuscript.py, Placement): the piece of writing of its line, the extra glyph in
front of the line, the type of its locus, and the picture of its page, against corpus and ZL where they come from.
"""

import corpus
import pytest
import page_readings
from collections import Counter

from box import sources
from box.sources import paths
from box.sources import manuscript


@pytest.fixture(scope="module")
def zl_words():
    return sources.pages("zl", kind="PLCR").words()


@pytest.fixture(scope="module")
def zl_tokens():
    with paths.in_data(), manuscript.transcription_corpus("zl"):
        return {(f"{t.page}.{t.locus}", t.place): t for t in corpus.tokens()}


def test_under_zl_every_word_is_its_token_with_part_and_sign(zl_words, zl_tokens):
    assert len(zl_words) == len(zl_tokens)
    for word in zl_words:
        token = zl_tokens[(word.locus, word.index + 1)]
        assert word.part == token.part
        assert (f"{word.sign_kind}:{word.sign}" if word.sign else "-") == (token.letter if token.place == 1 else "-")


def test_the_signs_are_the_letters_layer_of_a23(zl_words):
    signs = Counter(word.sign_kind for word in zl_words if word.sign)
    assert set(signs) == {"L", "P"}
    assert all(word.index == 0 for word in zl_words if word.sign)


def test_a_line_broken_by_a_drawing_counts_its_pieces(zl_words):
    by_line: dict[str, list[int]] = {}
    for word in zl_words:
        by_line.setdefault(word.locus, []).append(word.part)
    broken = [parts for parts in by_line.values() if max(parts) > 1]
    assert broken
    assert all(parts == sorted(parts) and parts[0] == 1 for parts in by_line.values())


def test_the_locus_type_is_the_kind_and_its_letter(zl_words):
    assert all(word.locus_type[0] == word.kind for word in zl_words)
    labels = Counter(word.locus_type for word in zl_words if word.kind == "L")
    assert {"L0", "Lz", "Lf", "Ls", "Ln", "Lt", "Lc"} <= set(labels)


def test_his_page_counts_the_pieces_by_his_drawing_marks():
    page = "f49v"
    with paths.in_data():
        lines = {line.locus: line for line in page_readings.load(page, "remotefox")}
    words = sources.pages(only=frozenset({page}), kind="PL").words()
    assert {w.source.reading for w in words} == {"remotefox"}
    for word in words:
        line = lines[word.locus]
        k = next(i for i, w in enumerate(line.words) if w.variants == word.variants and i >= word.index)
        assert word.part == 1 + line.spaces[: k + 1].count("/")
    assert max(w.part for w in words) == 2


def test_his_page_takes_the_sign_zl_gives_its_locus(zl_words):
    zl_signs = {w.locus: (w.sign_kind, w.sign) for w in zl_words if w.sign and w.page in sources.read_pages()}
    his = {w.locus: (w.sign_kind, w.sign) for w in sources.pages(only=frozenset(sources.read_pages())).words() if w.sign}
    assert his == zl_signs


def test_a_page_carries_its_picture(zl_tokens):
    pictures = {t.page: t.picture for t in zl_tokens.values()}
    for page in sources.pages("zl"):
        assert page.picture == pictures[page.name]
