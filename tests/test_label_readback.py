import pytest
import label_readback as lr


def test_first_glyph_takes_ch_sh_and_numbered_signs_whole():
    assert lr.first_glyph("okedy") == "o"
    assert lr.first_glyph("chody") == "ch"
    assert lr.first_glyph("sheody") == "sh"
    assert lr.first_glyph("@169;dy") == "@169;"


@pytest.mark.integration
def test_label_pages_are_lines_of_one_word_with_the_first_glyph_as_the_sign():
    pages = lr.label_pages("rest", ("2",), 40)
    page = pages["2"]
    assert page.size == 40 and all(len(line) == 1 for line in page.lines)
    assert page.blocks == [[k] for k in range(40)] and len(page.row_sign) == 40
    whole = lr.label_pages("whole", ("2",), 40)["2"]
    assert any(len(lr.gr.Page.canonical(a)) > len(lr.gr.Page.canonical(b)) for a, b in zip(whole.words, page.words))
