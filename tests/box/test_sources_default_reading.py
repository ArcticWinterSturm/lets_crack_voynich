import pytest

import corpus
import page_readings as pr
import reading_templates as rt
from box import sources
from box.sources import paths


def test_his_reading_is_the_default_where_he_has_read_the_page():
    for name in sources.read_pages():
        text = sources.page(name)
        assert [source.reading for source in text.provenance] == ["remotefox"], name
        assert text.provenance[0].name == f"remotefox/cteni/{name}.txt"


def test_the_default_text_of_a_read_page_is_his_file_word_for_word():
    for name in sources.read_pages():
        with paths.in_data():
            his = [[w.variants for w in line.words] for line in pr.load(name, "remotefox") if line.kind == "P"]
        assert [[w.variants for w in line] for line in sources.page(name).lines()] == his, name


def test_the_read_pages_are_the_files_he_has_filled():
    with paths.in_data():
        filled = {name for name in pr.FIVE_PAGES if (pr.READINGS_DIR / f"{name}.txt").read_text(encoding="utf-8") != rt.HEADER.format(page=name, scan=rt.scan_line(name)) + "\n" + pr.zl_template(name)}
    assert set(sources.read_pages()) == filled


@pytest.mark.parametrize("name", [p for p in pr.FIVE_PAGES if p not in pr.READ_BY_REMOTEFOX])
def test_a_template_he_has_not_filled_is_zl_and_says_so(name):
    (source,) = sources.page(name).provenance
    assert source.reading == "zl" and "not filled" in source.note


def test_zl_only_by_name():
    (source,) = sources.page("f66r", reading="zl").provenance
    assert source.reading == "zl" and source.name == "data/corpus/tokens.tsv"
    assert sources.page("f66r", reading="zl").words() != sources.page("f66r").words()


def test_a_layer_learned_on_the_text_is_refused_on_his_pages_and_not_on_zl():
    with pytest.raises(ValueError, match="alternatives"):
        sources.page("f66r", layers=("noise", "letters"))
    assert sources.page("f66r", reading="zl", layers=("noise", "letters")).words()
    assert sources.page("f66r", layers=("noise",)).words()


def test_an_unknown_reading_fails():
    with pytest.raises(ValueError, match="unknown reading"):
        sources.pages("paper")


def test_zl_stays_zl_when_a_script_has_switched_corpus_to_his_reading():
    try:
        corpus.use_reading("remotefox")
        found = sources.page("f66r", reading="zl")
        assert corpus.READING == "remotefox"
    finally:
        corpus.use_reading("zl")
    assert found.words() == sources.page("f66r", reading="zl").words()
