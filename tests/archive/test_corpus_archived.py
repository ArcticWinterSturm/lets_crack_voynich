"""
The tests of tests/test_corpus.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import corpus


def test_the_cut_to_the_end_is_the_cut_of_the_study_of_words_written_once():
    import words_once

    book = words_once.Manuscript()
    alone = {word for word, n in book.clean.items() if n >= words_once.COMMON}
    for row in book.text_rows:
        assert tuple(corpus.words_of(row.token, ("noise", "letters", "pieces", "merged"))) == book.cutter.to_the_end(row.whole)
        assert tuple(corpus.words_of(row.token, ("noise", "letters", "standing", "merged"))) == book.cutter.into_words(row.whole, alone)
