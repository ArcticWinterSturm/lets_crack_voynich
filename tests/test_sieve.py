import random
import itertools

import canon_alphabet as canon
import sieve_targets as st
import sieve_grammar as sg


def test_coarse_merges_every_reading_of_a_bench():
    for written in ("sh", "ckh", "cth", "shey", "qockhy", "chedy"):
        units = canon.unit_readings(written)
        forms = {st.coarse(tuple(s for part in combo for s in part)) for combo in itertools.product(*units)}
        assert len(forms) == 1, (written, forms)


def test_coarse_keeps_k_and_t_apart_and_hooks_r_s_only_on_request():
    assert st.coarse(("e", "k", "e")) == ("[k]",)
    assert st.coarse(("t", "e", "e")) == ("[t]",)
    assert st.coarse(("d", "e", "e")) == st.coarse(("e", "s", "e")) == ("[S]",)
    assert st.coarse(("o", "r")) == ("o", "r")
    assert st.coarse(("o", "r"), hook=True) == st.coarse(("o", "s"), hook=True)
    assert st.coarse(("aiin",)) == ("aiin",)


def test_edit_cuts_daiin_into_d_and_aiin():
    wheel = sg.wheel()
    daiin = sg.units_of("daiin")
    assert sg.edit(daiin, "cut>aiin", wheel, (3, 0), 0) == ("aiin",)
    assert sg.edit(daiin, "cut<aiin", wheel, (3, 0), 0) == ("d",)
    assert sg.edit(sg.units_of("otey"), "cut>aiin", wheel, (3, 1), 0) == sg.units_of("otey")
    assert sg.edit(("o",), "first2", wheel, (3, 1), 0) is None


def test_aiin_from_ring_4_writes_every_row_cell():
    stat = sg.Device(sg.wheel(), sg.Program((2, "sign"), (), (4, "spoke"))).static()
    assert stat["writable"] == 1.0 and stat["distinct"] >= 4


def test_grammar_sizes():
    sizes = sg.grammar_size()
    assert sizes[2] == 144 and sizes[3] == 144 * len(sg.MIDS)
    assert sum(1 for _ in sg.programs(2)) == 144


def test_measures_see_a_planted_seam():
    rng = random.Random(1)
    starts = {"y": "q", "n": "d", "l": "o"}
    pages = []
    for _ in range(30):
        page = []
        for _ in range(12):
            line, last = [], rng.choice("ynl")
            for _ in range(9):
                end = rng.choice("ynl")
                line.append((starts[last], rng.choice("ekt"), end))
                last = end
            page.append(line)
        pages.append(page)
    values = st.measures(pages, rng)
    assert values["M1"] > 1.0
    assert values["M4"] < 0.1


def test_bench_e_reads_only_the_bare_bench_as_one_e():
    assert st.canonical_units("chedy") == ("e", "e", "e", "d", "y")
    assert st.canonical_units("chedy", "e") == ("e", "e", "d", "y")
    for written in ("cthy", "shey", "qokeedy", "ckhey"):
        assert st.canonical_units(written, "e") == st.canonical_units(written)


def test_bench_reading_switches_the_machine_side_and_restores_the_canon():
    before = sg.units_of("pchchy")
    assert before == ("p", "e", "e", "e", "e", "y")
    with sg.bench_reading("e"):
        assert sg.units_of("pchchy") == ("p", "e", "e", "y")
    assert sg.units_of("pchchy") == before
    assert sg.BENCH == "ee"
