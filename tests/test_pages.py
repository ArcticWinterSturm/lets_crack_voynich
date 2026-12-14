from collections import Counter
from pathlib import Path

from pages import main
from pages import sheet_hands
from pages import sheet_status
from pages import voynich_pages


def test_f115r_uses_both_inline_hands():
    pages = voynich_pages()
    page = next(p for p in pages if p.name == "f115r")
    loci = list(page.loci_with_hands())
    assert page.hand == "?"  # There is no page-wide hand to fall back to.
    assert [hand for hand, _ in loci] == ["2"] * 12 + ["3"] * 33
    assert [words for _, words in loci] == page.lines
    assert sum(len(words) for hand, words in loci if hand == "2") == 129
    assert sum(len(words) for hand, words in loci if hand == "3") == 331

    sheets = sheet_hands(pages)
    assert sheets["T", "2"] == {"2", "3"}
    assert Counter(sheet_status(hands) for hands in sheets.values()) == {"uniform": 49, "mixed": 3}


def test_hand_tags_persist_across_locus_types_and_reset_on_a_new_page(tmp_path: Path):
    source = tmp_path / "test.ivtff"
    source.write_text(
        """<f1r> <! $Q=A $B=1 $H=@>
<f1r.1,+P0> daiin
<f1r.2,+L0> <@H=2>?
<f1r.3,+P0> daiin
<f1r.4,+P0> daiin<@H=3>
<f1r.5,+C0> daiin
<f1r.6,+P0> <@H=@>daiin
<f1r.7,+P0> daiin
<f1r.8,+P0> <@H=2><@H=3>daiin
<f1r.9,+P0> daiin
<f1r.10,+P0> <@H=3>daiin
<f1v> <! $Q=A $B=1 $H=@>
<f1v.1,+P0> daiin
<f2r> <! $Q=A $B=2 $H=5>
<f2r.1,+P0> <@H=2>daiin
<f2v> <! $Q=A $B=2 $H=@>
<f2v.1,+P0> daiin
""",
        encoding="latin-1",
    )
    a, b, c, d = voynich_pages(source)
    assert [hand for hand, _ in a.loci_with_hands()] == ["?", "2", "3", "?", "?", "?", "?", "3"]
    assert [hand for hand, _ in a.loci_with_hands("other")] == ["3"]
    assert list(a.loci_with_hands("L")) == []  # the tag-only/unreadable label still set the following hand
    assert [hand for hand, _ in b.loci_with_hands()] == ["?"]
    assert [hand for hand, _ in c.loci_with_hands()] == ["5"]  # no override on a fixed-hand page
    assert [hand for hand, _ in d.loci_with_hands()] == ["?"]
    assert sheet_status(sheet_hands([a, b, c, d])["A", "1"]) == "mixed"
    assert sheet_status(sheet_hands([a, b, c, d])["A", "2"]) == "unresolved"


def test_hand_summary_reports_the_recognized_assignments(capsys):
    main()
    out = capsys.readouterr().out
    assert "paragraph words by hand: 1: 10481, 2: 10935, 3: 12034, 4: 540, 5: 873" in out
    assert "bifolia with text: 52; uniform 49, mixed 3, unresolved 0" in out
    assert "T2: mixed (2+3)" in out
