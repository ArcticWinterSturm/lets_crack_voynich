"""
box.sources is a facade over the old loaders (step 3 of the design): with reading="zl" it must give what they give,
row for row. These hold as long as the old modules are the implementation.
"""

import re

import pytest

import corpus
import metrics
import language_model
from box import sources
from box.sources import paths
from figures import f66r_signs
from box.sources import ring_table
from figures import f57v_turntable
from canon_alphabet import SH_CANON
from canon_alphabet import SH_LETTERS
from canon_alphabet import bench_with
from figures import f66r_figure as leaf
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


def test_the_canon_units_are_canon_alphabet_with_sh_canon():
    for word in sources.pages("zl", hands="1").words()[:3000]:
        assert word.units == tuple(unit_readings(word.written, sh_letters=SH_CANON))


def test_the_canon_of_7nov_reads_ch_and_sh_as_signs_and_changes_nothing_else():
    """T139 on the whole book: ch and sh one unit each as written where the reading before read e e and a bench; every other unit the same."""
    old, new = sources.pages("zl", alphabet=sources.BENCH_BEFORE_7NOV).words(), sources.pages("zl", alphabet=sources.BENCH_BEFORE_9NOV).words()
    assert [w.written for w in old] == [w.written for w in new]
    for o, n in zip(old, new):
        for spelling, old_units, new_units in zip(n.variants, o.alternatives, n.alternatives, strict=True):
            written = [unit for unit in unit_readings(spelling, sh_letters=SH_CANON)]
            assert len(old_units) == len(new_units) == len(written)
            for old_unit, new_unit in zip(old_units, new_units, strict=True):
                if new_unit in ((("ch",),), (("sh",),)):
                    assert old_unit in (((("e", "e"),)), SH_NINE + bench_with("y"))
                else:
                    assert new_unit == old_unit
        if "ch" not in n.written and "sh" not in n.written:
            assert n.readings() == o.readings()


@pytest.mark.parametrize("reading", ["zl", "remotefox"])
def test_the_canon_of_9nov_reads_a_bench_gallows_as_one_unit_and_changes_nothing_else(reading):
    """On the whole book: a bench gallows (ckh ...) and a bare c before a gallows (ct ...) one unit as written where BENCH_BEFORE_9NOV reads the bench in its orders; every other unit the same."""
    old, new = sources.pages(reading, alphabet=sources.BENCH_BEFORE_9NOV).words(), sources.pages(reading).words()
    assert [w.written for w in old] == [w.written for w in new]
    benches = 0
    for o, n in zip(old, new):
        for spelling, old_units, new_units in zip(n.variants, o.alternatives, n.alternatives, strict=True):
            assert len(old_units) == len(new_units)
            for old_unit, new_unit in zip(old_units, new_units, strict=True):
                if len(new_unit) == 1 and re.fullmatch(r"c[ktpf]h?", new_unit[0][0]):
                    sign = new_unit[0][0][1]
                    assert old_unit == (bench_with(sign) if new_unit[0][0].endswith("h") else (("e", sign), *bench_with(sign)))
                    benches += 1
                else:
                    assert new_unit == old_unit
        if not re.search(r"c[ktpf]", n.written):
            assert n.readings() == o.readings()
    assert benches > 1000


def test_the_canon_adds_the_bench_with_y_to_sh_and_changes_nothing_else():
    """The canon of 26 Oct against the reading before it, on the whole book: a word without sh reads the same, sh gains the three benches with y after its nine."""
    before = sources.Alphabet(sh_bench=True, ch_bench=True, sh_letters=sources.alphabet.SH_BEFORE_26OCT, bench="split")
    old, new = sources.pages("zl", alphabet=before).words(), sources.pages("zl", alphabet=sources.BENCH_BEFORE_7NOV).words()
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
        his, raw = ring_table.load_rings(), f57v_turntable.ring_items()
    assert {ring: [(i.text, i.start, i.end) for i in items] for ring, items in sources.wheel.rings().items()} == his
    assert {f"prstenec{ring}": [(i.text, i.start, i.end) for i in items] for ring, items in sources.wheel.rings("transliteration").items()} == raw


def test_the_device_is_wheel_programs_over_the_rings():
    device = sources.wheel.device()
    with paths.in_data():
        assert device.rings == ring_table.load_rings()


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


def test_f66r_column_is_the_table_of_the_leaf_with_his_texts():
    with paths.in_data():
        rows = leaf.read_rows()
    table = [f66r_signs.shown(row.text) for row in rows["slovo"] + rows["znak"]]
    mine = [sign.word.written.replace("@", "").replace(";", "") for sign in sources.f66r.column()]
    assert mine == table


def test_the_paper_lines_are_the_lines_f66r_figure_reads():
    with paths.in_data():
        paper = leaf.read_paper()
    assert [len(line) for line in sources.f66r.lines("paper")] == [sum(word.count(",") + 1 for word in words) for words in paper]
