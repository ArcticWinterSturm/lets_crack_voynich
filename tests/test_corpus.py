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
