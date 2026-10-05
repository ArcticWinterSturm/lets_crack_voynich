import os
import pytest
import corpus
from lines import voynich_paragraphs


@pytest.mark.parametrize("language", ["A", "B"])
def test_corpus_as_written_is_the_text_the_old_reader_gives(language):
    assert corpus.paragraphs(("unreadable", "merged"), language=language) == voynich_paragraphs(language)


def test_layers_only_take_words_away_or_cut_them():
    for token in corpus.tokens():
        assert "".join(token.careful.split()) == token.written
        assert "".join(token.loose.split()) == token.written
        assert token.written.endswith(token.stem)


def test_the_ends_layer_replaces_only_the_final_m_of_the_last_word_of_a_line():
    marked = [token for token in corpus.tokens() if token.end != "-"]
    assert marked
    for token in corpus.tokens():
        assert "".join(token.careful_restored.split()) == token.restored
        assert "".join(token.loose_restored.split()) == token.restored
        if token.end == "-":
            assert token.restored == token.written

    for token in marked:
        mark, glyphs = token.end.split(">")
        assert mark == corpus.END and token.written.endswith(mark)
        assert token.kind == "P" and token.place == token.length and token.noise == "-" and token.letter == "-"
        assert sorted(glyphs) in (sorted(corpus.STANDS_FOR), ["l"], ["r"])
        assert token.restored == token.written[: -len(mark)] + (glyphs if len(glyphs) == 1 else mark)


def test_the_ends_layer_keeps_every_other_word_and_the_other_layers_do_not_see_it():
    for layers in ((), ("noise", "letters"), ("noise", "letters", "careful"), ("noise", "letters", "loose")):
        changed = 0
        for token in corpus.tokens():
            plain, restored = corpus.words_of(token, layers), corpus.words_of(token, layers + ("ends",))
            if plain == restored:
                continue

            changed += 1
            assert corpus.decided(token)
            assert "".join("".join(word) for word in plain)[:-1] == "".join("".join(word) for word in restored)[:-1]
        assert changed == sum(corpus.decided(token) for token in corpus.tokens())


def test_the_end_is_decided_only_by_a_one_sided_family():
    inside = corpus.Counter({"okar": 60, "okal": 3, "dar": 40, "dal": 30, "otam": 9, "otar": 50, "sor": 2, "sol": 2})
    assert corpus.end_of("okam", inside) == "r"
    assert corpus.end_of("dam", inside) == "rl"
    assert corpus.end_of("otam", inside) is None
    assert corpus.end_of("som", inside) is None
    assert corpus.end_of("okar", inside) is None
