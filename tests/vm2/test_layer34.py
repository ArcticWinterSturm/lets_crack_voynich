"""
VM2 layers 3 and 4 on plants (voynich-dev, "Kontrola"): Latin (the plant text, held out of the language model)
written by Program 0 with a switch on, with the scribe's local errors (4 % of the words), read back. Every switch:
the plant comes back with it (letters given back over a floor); with it off it does not, or much worse; the same
code on the words shuffled inside every section scores lower. Settings (view, start of the alphabet, rotation) are
ones where the switch changes most of what the plant writes (calibrated 1 Nov 2026, again 2 Nov on his wheel with s and `d as`; scripts/vm2/README.md).
"""

import sys
import random
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import core
from vm2 import check
from vm2 import lattices
from vm2 import segments
from vm2 import program0 as p0
from box.wheel import geometry_vm

FLOOR = 0.6
MARGIN = 0.25


@pytest.fixture(scope="module")
def tables():
    return geometry_vm.build_tables("12|34")


@pytest.fixture(scope="module")
def plain():
    return check.latin_words(160)


@pytest.fixture(scope="module")
def machines(tables):
    built = {}

    def get(options):
        if options not in built:
            w, tabs = p0.world(options, tables)
            built[options] = check.machine(p0.program(w, tabs, options, tables), w)
        return built[options]

    return get


def plant_of(m, plain, view, origin, rotation=0, share=check.ERROR_SHARE, lines=check.LINES_PER_SECTION, prefer=None):
    holes = p0.holes(m.compiled, m.world, view=view, origin=origin, rotation=rotation)
    text = check.layout(len(plain), holes, lines=lines)
    return check.write(m, text, plain, random.Random(1), share=share, prefer=prefer)


def text_for(m, plant, view, origin, rotation=0):
    holes = p0.holes(m.compiled, m.world, view=view, origin=origin, rotation=rotation)
    return core.Text(plant.text.line_of_word, plant.text.seg_start, np.array([holes] * len(plant.text.holes)))


def three(machines, on, off, plain, view, origin, rotation, **read):
    """Letters back: the plant read with the switch, without it, and the shuffled plant with it; the scores."""
    m = machines(on)
    plant = plant_of(m, plain, view, origin, rotation)
    d, _ = check.read(m, plant, **read)
    mo = machines(off)
    do, _ = check.read(mo, plant, text=text_for(mo, plant, view, origin, rotation))
    shuffled = plant.shuffled(random.Random(2))
    ds, _ = check.read(m, shuffled, **read)
    return (
        check.back(d, plant.plain),
        check.back(do, plant.plain),
        check.back(ds, shuffled.plain),
        check.score(d, plant.text),
        check.score(ds, shuffled.text),
    )


def test_switches_off_are_program_0_as_drawn(tables):
    """Every switch off: the program is examples/program0.vm2 and the world is layer 1's 18 views, view for view."""
    world, tabs = p0.world(p0.Options(), tables)
    assert p0.program(world, tabs).text() == p0.asm.parse(p0.EXAMPLE.read_text()).text()
    assert len(world.names) == 18
    full, _ = p0.world(p0.Options(gap="bench+shift", ops=True, errors=True), tables)
    assert full.names[:18] == world.names
    assert np.array_equal(full.cell_col[: len(world.cell_col)], world.cell_col)


def test_the_jump_of_the_quarter_is_a_switch(tables):
    """Program 0's next quarter, or the previous or opposite one: only the step of Q differs."""
    world, tabs = p0.world(p0.Options(), tables)
    built = {jump: p0.program(world, tabs, p0.Options(jump=jump)).text() for jump in p0.JUMPS}
    for jump, step in p0.JUMPS.items():
        assert f"ADD Q, Q, ONE, #{step}, 4" in built[jump]
    body = {jump: text.split("\n", 1)[1] for jump, text in built.items()}
    assert body["prev"].replace("Q, ONE, #3, 4", "Q, ONE, #2, 4") == body["opposite"]
    p0.asm.compile_program(p0.program(world, tabs, p0.Options(jump="opposite")))
    assert p0.Options(jump="next").plain and not p0.Options(jump="prev").plain
    with pytest.raises(ValueError):
        p0.Options(jump="sideways")


@pytest.mark.parametrize(
    "name, on, view, origin, rotation",
    [
        ("ops", p0.Options(gap="next", ops=True), "r4.whole", 0, 60),
        ("hit", p0.Options(gap="next", hit=True), "r3.whole", 10, 340),
        ("bench", p0.Options(gap="bench+next"), "r4.whole", 8, 300),
        ("shift", p0.Options(gap="shift"), "r4.whole", 0, 340),
    ],
)
def test_switch_reads_its_plant_back(machines, plain, name, on, view, origin, rotation):
    back, off, shuffled, score, null = three(machines, on, p0.Options(gap="next"), plain, view, origin, rotation)
    print(f"{name}: on {back:.3f} off {off:.3f} shuffled {shuffled:.3f}; score {score:.2f} null {null:.2f}")
    assert back >= FLOOR
    assert off <= back - MARGIN
    assert shuffled <= back - 0.15
    assert null < score


def test_gap_next_against_program_0_as_said(machines, plain):
    back, off, shuffled, score, null = three(machines, p0.Options(gap="next"), p0.Options(), plain, "r4.whole", 5, 0)
    assert back >= FLOOR and off <= back - MARGIN and shuffled <= back - 0.15 and null < score


def test_sections_reset_where_the_plant_resets(machines, plain):
    """A plant with the state reset on every line (the beak's shift persists), read by line and by page."""
    m = machines(p0.Options(gap="shift"))
    plant = plant_of(m, plain, "r4.whole", 0, 340, lines=1)
    d, _ = check.read(m, plant)
    page = core.Text(plant.text.line_of_word, np.r_[True, np.zeros(len(plain) - 1, dtype=bool)], plant.text.holes)
    dp, _ = check.read(m, plant, text=page)
    by_line, by_page = check.back(d, plant.plain), check.back(dp, plant.plain)
    print(f"sections: by line {by_line:.3f}, by page {by_page:.3f}")
    assert by_line >= FLOOR and by_page <= by_line - MARGIN


def test_section_path_is_one_path(machines, plain):
    """The section's best path is one path of the machine (no word starts where the word before did not end), the
    word by word reading of layer 2 is not; the section's value is at least the old one's."""
    m = machines(p0.Options(gap="next"))
    short = [x for x in check.latin_words(400) if len(x) <= 5][:160]
    plant = plant_of(m, short, "r4.whole", 5)
    built = lattices.build([[(w, frozenset())] for w in plant.cipher], m.world, pieces="world")
    best = core.sections(m, built.lattice, plant.text, "best")
    old = core.decode(m, built.lattice, plant.text)

    def broken(d):
        return sum(
            1
            for t in range(1, len(d.letters))
            if not plant.text.seg_start[t] and d.letters[t] is not None and d.letters[t - 1] is not None and d.states[t][0] != d.states[t - 1][1]
        )

    assert broken(best) == 0 and broken(old) > 0
    assert check.back(best, plant.plain) >= FLOOR
    ends = list(np.flatnonzero(plant.text.seg_start)[1:]) + [len(short)]
    assert float(best.section_value[plant.text.seg_start].sum()) >= float(sum(old.top[b - 1] for b in ends)) - 1e-6


def test_sum_over_paths_finds_the_start_of_the_alphabet(machines, plain):
    """The section's sum over its paths (forward) ranks the true start of the alphabet first of 17; on the shuffled
    plant the margin to the second is smaller."""
    m = machines(p0.Options(gap="next"))
    plant = plant_of(m, plain, "r4.whole", 5)
    margins = []
    for words in (plant, plant.shuffled(random.Random(3))):
        built = lattices.build([[(w, frozenset())] for w in words.cipher], m.world, pieces="world")
        sums = []
        for origin in range(17):
            got = core.sections(m, built.lattice, text_for(m, words, "r4.whole", origin), "sum")
            sums.append(check.score(got, words.text))
        assert int(np.argmax(sums)) == 5
        margins.append(sorted(sums)[-1] - sorted(sums)[-2])
    assert margins[1] < margins[0]


def test_envelope_input_and_the_wheel_profile(machines, plain):
    """The plant as written (EVA), its words decomposed by the envelope: read back in the wheel profile (sh, ch
    signs of the wheel), much worse in the canon before 1 Nov (ch = e e, sh the bench)."""
    m = machines(p0.Options(gap="next"))
    plant = plant_of(m, plain, "r4.whole", 5)
    eva = ["".join(w) for w in plant.cipher]
    got = {}
    for profile in ("wheel", "bench"):
        words = [lattices.chains_of_spellings((e,), profile) for e in eva]
        built = lattices.build(words, m.world, pieces="envelope")
        got[profile] = check.back(core.sections(m, built.lattice, plant.text, "best"), plant.plain)
    print(f"envelope: wheel {got['wheel']:.3f}, bench {got['bench']:.3f}")
    assert got["wheel"] >= FLOOR and got["bench"] <= got["wheel"] - MARGIN


def test_scribe_errors_as_choose(machines, plain):
    """
    30 % of the words with an error: the pointer slipped one sign or a copy error. The program's CHOOSE (twin views)
    reads the slipped words back, W's tolerance the copied ones, each against a reading with neither; over the
    tolerance CHOOSE adds little (a slipped piece is often one letter off the right one), printed, not asserted.
    """
    m = machines(p0.Options(gap="next", errors=True))
    plant = plant_of(m, plain, "r4.whole", 0, 300, share=0.30)
    slipped = [t for t, kind in plant.errors if kind == "piece"]
    copied = [t for t, kind in plant.errors if kind == "copy"]
    assert len(slipped) >= 8 and len(copied) >= 8

    def on(words, d):
        return check.latin17.letters_back([d.letters[t] for t in words], [plant.plain[t] for t in words])

    plain_m = machines(p0.Options(gap="next"))
    plain_text = text_for(plain_m, plant, "r4.whole", 0, 300)
    neither, _ = check.read(plain_m, plant, text=plain_text)
    choose, _ = check.read(m, plant, errors=lattices.Errors(substitution=1e6))
    tolerance, _ = check.read(plain_m, plant, errors=lattices.Errors(), text=plain_text)
    both, _ = check.read(m, plant, errors=lattices.Errors())
    print(
        f"errors: slipped choose {on(slipped, choose):.3f} / neither {on(slipped, neither):.3f} / tolerance {on(slipped, tolerance):.3f} / both {on(slipped, both):.3f}; "
        f"copied tolerance {on(copied, tolerance):.3f} / neither {on(copied, neither):.3f}; all both {check.back(both, plant.plain):.3f}"
    )
    assert on(slipped, choose) >= on(slipped, neither) + 0.1
    assert on(copied, tolerance) >= on(copied, neither) + MARGIN
    assert check.back(both, plant.plain) >= FLOOR


def test_human_cost_weighs_the_pieces(machines, plain):
    """The scribe chooses the piece (whole 80 %, a cut 20 %): read with the choice and the human cost; whole items
    only (piece as a hole) much worse."""
    rng = random.Random(5)
    on = p0.Options(gap="next", piece="choose")
    m = machines(on)
    plant = plant_of(m, plain, "r4.whole", 5, prefer=lambda k: [0, 1, 2] if rng.random() < 0.8 else [1, 2, 0])
    d, _ = check.read(m, plant, cost=lattices.HumanCost())
    mo = machines(p0.Options(gap="next"))
    do, _ = check.read(mo, plant, text=text_for(mo, plant, "r4.whole", 5))
    back, off = check.back(d, plant.plain), check.back(do, plant.plain)
    print(f"human cost: choose + cost {back:.3f}, whole only {off:.3f}")
    assert back >= FLOOR and off <= back - MARGIN


def test_first_sign_sets_the_wheel(tables, machines, plain):
    """Every section's first sign aims the beak (layer 1's pair): read with the setting from that sign, the plant
    comes back; at the drawing with the sign left in the word, much worse."""
    m = machines(p0.Options(gap="next"))
    aims = p0.setting_choices(tables, ring=4)
    holes = p0.holes(m.compiled, m.world, view="r4.whole", origin=5)
    text = check.layout(len(plain), holes)
    plant, signs = check.with_first_signs(m, text, plain, aims, "T", random.Random(4))
    starts = np.flatnonzero(plant.text.seg_start).tolist()
    stripped = list(plant.cipher)
    for a in starts:
        stripped[a] = stripped[a][1:]
    first = [plant.cipher[a][0] for a in starts]
    rotations = p0.first_sign_setting(first, aims)
    set_holes = plant.text.holes.copy()
    at = m.compiled.holes.index("T")
    section_of_line = np.cumsum(plant.text.seg_start)[np.searchsorted(plant.text.line_of_word, np.arange(len(set_holes)))] - 1
    set_holes[:, at] = np.array(rotations)[section_of_line]
    on_text = core.Text(plant.text.line_of_word, plant.text.seg_start, set_holes)
    d, _ = check.read(m, check.Plant(plant.plain, stripped, stripped, on_text, []))
    do, _ = check.read(m, plant, text=text_for(m, plant, "r4.whole", 5, 0))
    back, off = check.back(d, plant.plain), check.back(do, plant.plain)
    print(f"first sign: {back:.3f}, at the drawing {off:.3f}; signs {signs}")
    assert back >= FLOOR and off <= back - MARGIN


def test_word_as_one_step(tables, plain):
    """Every plain letter one cipher word: prefix (the quarter), one piece, an ending (how far the pointer moves).
    Read as words of one step it comes back; read by Program 0 (pieces as letters) much worse; shuffled worse."""
    world, tabs = p0.world(p0.Options(), tables)
    m = check.machine(p0.word_step(world, tabs), world)
    holes = p0.word_step_holes(m.compiled, world, view="r4.whole", origin=5)
    letters = [x for word in plain for x in word][:240]
    plant, prefixes, endings = check.word_step_write(m, holes, letters, random.Random(6))

    def read(words, text):
        split = [p0.split_word(w) for w in words]
        built = lattices.build(
            [[lattices.chain_of_units(core_)] for _, core_, _ in split],
            world,
            pieces="world",
            word_inputs=[(k,) for k, _, _ in split],
            endings=[list(p0.SUFFIXES[1:])] * len(words),
            one_piece=True,
        )
        t = core.Text(text.line_of_word, text.seg_start, text.holes, np.array([[k] for k, _, _ in split], dtype=np.int32))
        return core.sections(m, built.lattice, t, "best")

    d = read(plant.cipher, plant.text)
    back = check.back(d, plant.plain)
    m0 = check.machine(p0.program(world, tabs), world)
    d0, _ = check.read(m0, plant, text=core.Text(plant.text.line_of_word, plant.text.seg_start, np.array([p0.holes(m0.compiled, world, view="r4.whole", origin=5)] * len(plant.text.holes))))
    off = check.back(d0, plant.plain)
    shuffled = plant.shuffled(random.Random(2))
    ds = read(shuffled.cipher, shuffled.text)
    null = check.back(ds, shuffled.plain)
    print(f"word as one step: {back:.3f}, Program 0 {off:.3f}, shuffled {null:.3f}")
    assert back >= FLOOR and off <= back - MARGIN and null <= back - 0.15


def test_sections_from_his_reading():
    """f58r by paragraph (his blank lines: 3 paragraphs), f66r by line (32), a list of places, the paper's loci."""
    lay = segments.layout(["f66r", "f58r"], segments.DEFAULT)
    assert lay.describe().startswith("660 words, 73 lines, 35 sections")
    f58r = segments.layout(["f58r"], segments.parse("paragraph"))
    assert [f58r.lines[f58r.line[a]] for a, _ in f58r.sections()] == ["f58r.1", "f58r.16", "f58r.26"]
    listed = segments.layout(["f58r"], segments.parse("page,f58r=f58r.5+f58r.20:3"))
    assert len(listed.sections()) == 3
    with pytest.raises(ValueError):
        segments.layout(["f58r"], segments.parse("page,f58r=f58r.99"))
