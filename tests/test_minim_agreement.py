from types import SimpleNamespace

from analysis.stranka import minim_agreement as ma


def line(text: str, alts: dict[str, tuple[str, ...]] | None = None) -> list[SimpleNamespace]:
    alts = alts or {}
    return [SimpleNamespace(written=w, variants=(w, *alts.get(w, ())), locus="f1r.1") for w in text.split()]


def test_align_pairs_words_and_joins_a_split_word():
    units, alone = ma.align(line("okcho dy daiin chariin"), line("okchody daiin charin", {"charin": ("chariin",)}))
    assert [(u.zl, u.his) for u in units] == [(("okcho", "dy"), ("okchody",)), (("daiin",), ("daiin",)), (("chariin",), ("charin",))]
    assert alone == []
    assert [u.differs for u in units] == [False, False, True]
    assert units[2].rescued and units[1].family


def test_words_on_one_side_are_listed_not_counted():
    units, alone = ma.align(line("daiin ol"), line("daiin"))
    assert len(units) == 1 and alone == [("f1r.1", "ZL only", "ol")]
