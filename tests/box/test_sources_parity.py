"""
box.sources is a facade over the old loaders (step 3 of the design): with reading="zl" it must give what they give,
row for row. These hold as long as the old modules are the implementation.
"""

import pytest

import corpus
import metrics
import lamac_kolo
import f57v_turntable
import language_model
import fingerprints as fp
import f66r_figure as leaf
import f66r_wheel_match as match
from box import sources
from box.sources import paths
from canon_alphabet import SH_CANON
from canon_alphabet import SH_LETTERS
from canon_alphabet import bench_with
from canon_alphabet import unit_readings

SH_NINE = tuple(r for x in SH_LETTERS for r in bench_with(x))
STACKS = [(), metrics.LAYERS["written"], metrics.LAYERS["careful"], metrics.LAYERS["bucket"], metrics.LAYERS["clean"] + ("merged",)]


def nested(text):
    return [[[w.written for w in line] for line in paragraph] for page in text for paragraph in page.paragraphs]


@pytest.mark.parametrize("layers", STACKS, ids=lambda layers: "+".join(layers) or "as written")
def test_zl_is_corpus_paragraph_for_paragraph(layers):
    with paths.in_data():
        old = [[["".join(w) for w in line] for line in paragraph] for paragraph in corpus.paragraphs(layers)]
    assert nested(sources.pages("zl", layers=layers)) == old


def test_zl_filters_are_corpus_filters():
    with paths.in_data():
        old = [[["".join(w) for w in line] for line in paragraph] for paragraph in corpus.paragraphs((), language="B", hands="23", broken=False, pictures="STB")]
    assert nested(sources.pages("zl", language="B", hands="23", broken=False, pictures="STB")) == old


def test_zl_labels_are_corpus_lines():
    with paths.in_data():
        old = [["".join(w) for w in line] for line in corpus.lines(kind="L")]
    assert [[w.written for w in line] for line in sources.lines("zl", kind="L")] == old


def test_units_and_readings_before_26oct_are_the_old_canon_and_fingerprints():
    before = sources.Alphabet(sh_letters=sources.alphabet.SH_BEFORE_26OCT)
    for word in sources.pages("zl", hands="1", alphabet=before).words()[:3000]:
        assert word.units == tuple(unit_readings(word.written))
        assert word.readings() == fp.readings(tuple(corpus.glyphs_of(word.written, False)), alphabet="units")


def test_the_canon_units_are_canon_alphabet_with_sh_canon():
    for word in sources.pages("zl", hands="1").words()[:3000]:
        assert word.units == tuple(unit_readings(word.written, sh_letters=SH_CANON))


def test_the_canon_adds_the_bench_with_y_to_sh_and_changes_nothing_else():
    """The canon of 26 Oct against the reading before it, on the whole book: a word without sh reads the same, sh gains the three benches with y after its nine."""
    before = sources.Alphabet(sh_letters=sources.alphabet.SH_BEFORE_26OCT)
    old, new = sources.pages("zl", alphabet=before).words(), sources.pages("zl").words()
    assert [w.written for w in old] == [w.written for w in new]
    for o, n in zip(old, new):
        for old_units, new_units in zip(o.alternatives, n.alternatives, strict=True):
            for old_unit, new_unit in zip(old_units, new_units, strict=True):
                assert new_unit == (old_unit + bench_with("y") if old_unit == SH_NINE else old_unit)
        if "sh" not in n.written:
            assert n.readings() == o.readings()
        else:
            assert set(o.readings()) <= set(n.readings())


def test_the_rings_are_lamac_kolo_and_the_transliteration_the_table():
    with paths.in_data():
        his, raw = lamac_kolo.load_rings(), f57v_turntable.ring_items()
    assert {ring: [(i.text, i.start, i.end) for i in items] for ring, items in sources.wheel.rings().items()} == his
    assert {f"prstenec{ring}": [(i.text, i.start, i.end) for i in items] for ring, items in sources.wheel.rings("transliteration").items()} == raw


def test_the_device_is_wheel_programs_over_the_rings():
    device = sources.wheel.device()
    with paths.in_data():
        assert device.rings == lamac_kolo.load_rings()


@pytest.mark.parametrize("tokenizer", ["metrics", "model"])
def test_corpora_tokenize_as_metrics_and_language_model(tokenizer):
    name = "latin_viterbo_de_balneis"
    found = list(sources.corpora.words("latin", tokenizer=tokenizer, only=name))
    with paths.in_data():
        if tokenizer == "metrics":
            assert found == [["".join(w) for w in metrics.language_words(paths.PERIOD / f"{name}.txt")]]
        else:
            reader = language_model.Language.__new__(language_model.Language)
            reader._set_reading("latin", "none", None, "none")
            assert found == list(reader._written_words_by_line(only=name))


def test_corpora_model_lowers_after_the_compatibility_decomposition():
    """The one place model parts from language_model: its TRADE MARK SIGN decomposes to TM, lowered here to tm."""
    letters = set()
    for line in sources.corpora.words("latin", tokenizer="model", only="latin_bernard_gordon_de_crisi"):
        letters.update(*line)
    assert letters == set("abcdefghijklmnopqrstuvxyz")


def test_f66r_blocks_are_the_groups_of_f66r_wheel_match():
    with paths.in_data():
        rows = leaf.read_rows()
        on_paper, by_height = match.groups_on_paper(rows), match.groups_of_signs(rows)
    assert [len(b.signs) for b in sources.f66r.blocks("paper")] == [len(g) for g in on_paper]
    assert [len(b.signs) for b in sources.f66r.blocks("height")] == [len(g) for g in by_height]


def test_f66r_column_is_the_table_of_the_leaf_with_his_texts():
    with paths.in_data():
        rows = leaf.read_rows()
    table = [match.shown(row.text) for row in rows["slovo"] + rows["znak"]]
    mine = [sign.word.written.replace("@", "").replace(";", "") for sign in sources.f66r.column()]
    assert mine == table


def test_the_paper_lines_are_the_lines_f66r_figure_reads():
    with paths.in_data():
        paper = leaf.read_paper()
    assert [len(line) for line in sources.f66r.lines("paper")] == [sum(word.count(",") + 1 for word in words) for words in paper]
