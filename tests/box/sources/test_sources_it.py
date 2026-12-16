"""
reading="it": Takahashi's transcription as a second witness of the text, read through the same door as ZL.
"""

from box import sources


def test_it_is_its_own_source_and_not_zl():
    it = sources.page("f1r", reading="it")
    zl = sources.page("f1r", reading="zl")
    assert {page.source.reading for page in it} == {"it"}
    assert next(iter(it)).source.name.endswith("tokens_it.tsv")
    assert [w.written for w in it.words()] != [w.written for w in zl.words()]


def test_it_keeps_the_page_variables_and_the_paragraphs():
    page = next(iter(sources.page("f103r", reading="it")))
    assert (page.hand, page.language) == ("3", "B")
    assert page.paragraphs and page.paragraphs[0][0][0].written == "pchedal"


def test_the_switch_of_corpus_is_put_back():
    import corpus

    before = corpus.READING
    sources.page("f1r", reading="it")
    assert corpus.READING == before
