"""
T135, every reading of a word: the lattice of a word's readings, legacy (the first canonical reading, as waves 1-3
ran) against all; all reads a word of one reading bit for bit as legacy, a word of several as the book-weighted
mean of its readings (the word steps per end class), and a plant is drawn with the manuscript's benches.
"""

import sys
import math
import pytest
import random
import dataclasses
import numpy as np
from box import sources
from box.sources import f66r
from box.wheel import readback
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2
from bruteforcers.geo_readback import geo_readback3 as g3


@pytest.fixture(scope="module")
def world():
    return readback.World.build()


@pytest.fixture(scope="module")
def page():
    return readback.Page.of_f66r()


@pytest.fixture(scope="module")
def bench_page():
    """f66r read before 7 Nov 2026 (sh the bench with s, r, d or y: the words of twelve readings T135 was built on)."""
    lines = f66r.lines
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(f66r, "lines", lambda reading="remotefox", alphabet=None: lines(reading, sources.BENCH_BEFORE_7NOV))
        return readback.Page.of_f66r()


@pytest.fixture(scope="module")
def sh_word(bench_page):
    return next(word for word in bench_page.words if len(word) == 12 and readback.Page.canonical(word)[-1] != "e")


@pytest.fixture(scope="module")
def last_sh(bench_page):
    """A word ending in sh: its readings end in e or in the sign of sh (the word steps read the last unit)."""
    return next(word for word in bench_page.words if len(word) == 12 and len({r[-1] for r in word}) > 1)


class Quiet:
    def advance(self, *args) -> None:
        pass


def test_one_reading_is_the_chain_of_its_units(world):
    lattice = readback.Lattice.of(frozenset({("o", "k", "e")}), "all", world.units)
    assert lattice.after == ({"o": 1}, {"k": 2}, {"e": 3}, {})
    assert lattice.ends == (readback.WordEnd((3,), ("o", "k", "e")),) and not lattice.weighted
    assert [span for span, _ in lattice.spans(0, 2)] == [("o",), ("o", "k")]


def test_legacy_takes_the_first_canonical_reading(world, sh_word):
    lattice = readback.Lattice.of(sh_word, "legacy", world.units)
    assert lattice.size == len(readback.Page.canonical(sh_word)) + 1
    assert lattice.ends[0].reading == readback.Page.canonical(sh_word) == min(sh_word, key=lambda r: (len(r), r))


def test_the_readings_of_a_word_share_their_nodes_and_every_one_is_a_path(world, sh_word):
    lattice = readback.Lattice.of(sh_word, "all", world.units)
    trie = len({r[:a] for r in sh_word for a in range(len(r) + 1)})
    assert lattice.size < trie / 2
    ends = {node for end in lattice.ends for node in end.nodes}
    assert all(lattice.follow(0, reading) in ends for reading in sh_word)
    paths = {(): 0}
    for _ in range(max(map(len, sh_word))):
        paths = {**paths, **{p + (u,): t for p, n in paths.items() for u, t in lattice.after[n].items()}}
    assert {p for p, n in paths.items() if n in ends} == set(sh_word)
    assert sum(end.share for end in lattice.ends) == pytest.approx(1.0)


def test_all_reads_a_text_of_one_reading_a_word_bit_for_bit_as_legacy(world, page):
    text, _ = g2.make_text("plantA1", "2aq", page, world)
    wheel = machine_spaces.Wheel(world.real)
    for machine in g2.PLANTS["2a"].values():
        members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:4]
        a = g2.Reader(world, anchor=True, readings="legacy").run(text, wheel, machine.batch, members)
        b = g2.Reader(world, anchor=True, readings="all").run(text, wheel, machine.batch, members)
        assert a[0].tobytes() == b[0].tobytes() and a[1].tobytes() == b[1].tobytes()
    machine = g3.PLANTS["plantC4"]
    members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:4]
    a = g3.Reader3(world, anchor=True, readings="legacy").run(text, g3.Wheel3(world.real), machine.batch, members)
    b = g3.Reader3(world, anchor=True, readings="all").run(text, g3.Wheel3(world.real), machine.batch, members)
    assert np.allclose(a[0], b[0], rtol=1e-6) and (a[1] == b[1]).all()
    batch = readback.Batch("letter", "thread", "after", "cipherlast")
    single = page.with_lines([[frozenset({readback.Page.canonical(w)}) for w in line] for line in page.lines])
    a = readback.Reader(world, search_result.TOL, Quiet(), readings="legacy").run_batch(single, world.real, batch)
    b = readback.Reader(world, search_result.TOL, Quiet(), readings="all").run_batch(single, world.real, batch)
    assert a[0].tobytes() == b[0].tobytes()


def first_two(reader, page, words, machine, members, wheel) -> float:
    """log2 of the first two words of f66r with the given words in place, slips off (the state starts alike)."""
    lines = [list(line) for line in page.lines]
    lines[0][0], lines[0][1] = words
    trace: list = []
    reader.run(page.with_lines(lines), wheel, machine.batch, members, slips=False, trace=trace)
    return trace[0] + trace[1]


@pytest.mark.parametrize("step", ["none", "cipherlast"])
def test_all_is_the_book_weighted_mean_of_the_readings_and_moves_per_end_class(world, page, last_sh, step):
    mass = {r: math.prod(world.units.p(u) for u in r) for r in last_sh}
    total = sum(mass.values())
    wheel = machine_spaces.Wheel(world.real)
    second = page.words[1]
    for name in ("plantA1", "plantA3"):
        machine = g2.PLANTS["2a"][name]
        machine = machine_spaces.Machine(dataclasses.replace(machine.batch, step=step), machine.member)
        members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:3]
        every = first_two(g2.Reader(world, anchor=True, readings="all"), page, (last_sh, second), machine, members, wheel)
        each = sum(mass[r] / total * 2.0 ** first_two(g2.Reader(world, anchor=True, readings="legacy"), page, (frozenset({r}), second), machine, members, wheel) for r in last_sh)
        assert np.allclose(2.0**every, each, rtol=1e-4), (name, step)


def test_a_drawn_word_holds_what_was_written_and_the_canons_readings_of_its_bench():
    rng = random.Random(3)
    assert readback.drawn(("o", "e", "t", "e", "y"), rng, share=1.0) == frozenset({("o", "t", "e", "e", "y"), ("o", "e", "t", "e", "y"), ("o", "e", "e", "t", "y")})
    assert readback.drawn(("y", "e", "e", "d"), rng, share=1.0) == frozenset({("y", "e", "e", "d")})
    assert readback.drawn(("y", "e", "e", "d"), rng, share=0.0) == frozenset({("y", "e", "e", "d")})
    for _ in range(200):
        units = tuple(rng.choice("eetkdyo") for _ in range(rng.randint(1, 8)))
        assert units in readback.drawn(units, rng)


def test_a_plant_under_all_carries_words_with_readings_and_its_written_text_is_legacys(world, page):
    legacy, truth = g2.make_text("plantA1", "2aq", page, world, "legacy")
    every, truth_all = g2.make_text("plantA1", "2aq", page, world, "all")
    assert truth.plain == truth_all.plain
    assert all(next(iter(a)) in b for a, b in zip(legacy.words, every.words))
    # 13 and 8 (over 20 and 50 before) since sh is a sign of the wheel and only a bench gallows is drawn (T139, 7 Nov 2026)
    assert sum(len(w) > 1 for w in every.words) > 5
    timm, _ = g2.make_text("timm", "2aq", page, world, "all")
    assert sum(len(w) > 1 for w in timm.words) > 5


def test_new_runs_read_every_reading_under_a_registration_of_their_own(monkeypatch):
    for module, name in ((g2, "geo_readback2.py"), (g3, "geo_readback3.py")):
        monkeypatch.setattr(sys, "argv", [name, "run", "--text", "manuscript"])
        assert module.parse_args().readings == "all"
    legacy, every = g2.control_box("legacy"), g2.control_box("all")
    assert legacy.sha != every.sha and "T135" in every.registration["rule"]["changes"] and "T135" not in legacy.registration["rule"]["changes"]
    assert g3.control_box("legacy").sha != g3.control_box("all").sha
    with pytest.raises(ValueError):
        g2.control_box("canonical")


def test_the_floor_takes_the_reading_from_the_checkpoints_and_refuses_a_mix(tmp_path):
    import json
    from bruteforcers.geo_readback import geo_readback2_floor as floor

    paths = []
    for name, record in (("old", {}), ("new", {"readings": "all"})):
        paths.append(tmp_path / f"{name}.json")
        paths[-1].write_text(json.dumps(record))
    assert floor.readings_of([str(paths[0])]) == "legacy" and floor.readings_of([str(paths[1])]) == "all"
    with pytest.raises(ValueError):
        floor.readings_of([str(p) for p in paths])


@pytest.mark.parametrize("module, write, prefix", [(g2, "jobs6", "geo_readback2f_"), (g3, "jobs4", "geo_readback3e_")])
def test_the_rerun_jobs_read_every_reading_under_names_of_their_own(tmp_path, monkeypatch, module, write, prefix):
    import shlex

    monkeypatch.chdir(tmp_path)
    space = getattr(module, "SPACE", None)
    getattr(module, write)(None)
    assert getattr(module, "SPACE", None) == space
    names = []
    for path in module.READINGS_JOBS.values():
        for line in (tmp_path / path).read_text().splitlines():
            args = shlex.split(line.split(": ", 1)[1])
            assert args[args.index("--readings") + 1] == "all"
            names.append(args[args.index("--job") + 1])
    assert all(name.startswith(prefix) for name in names) and len(names) == len(set(names))
