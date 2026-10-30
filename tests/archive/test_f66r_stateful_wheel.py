import os
import sys
import random
import argparse
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
os.environ.setdefault("VOYNICH_OFFLINE", "1")

CODES = (
    ((), "sign"),
    (("below",), "whole"),
    (("below",), "proj_below"),
    (("below", "below"), "whole"),
    (("below", "next"), "half1"),
    (("quarter", "below"), "first2"),
    (("facing", "below"), "last2"),
)


@pytest.fixture(scope="module")
def world():
    os.chdir(ROOT / "data")
    import lamac_kolo as kolo
    import wheel_programs as wp
    import f66r_stateful_wheel as sw
    from language_model import Language

    grid = sw.Grid(wp.Wheel(kolo.load_rings()), "23", 0)
    lang = Language("ofr", "medieval")
    return sw, grid, lang, sw.make_plant(grid, lang, sw.PLANT)


def options(**kw):
    return argparse.Namespace(**({"mute": False, "homophones": 1} | kw))


def test_canon_reduces_to_the_wheel_alphabet(world):
    sw = world[0]
    assert sw.canon("otcheo") == ("o", "t", "e", "e", "e", "o")
    assert sw.canon("daiin") == ("d", "aiin")
    assert sw.canon("cheg") == ("e", "e", "e", "m")
    assert sw.canon("ykees") == ("y", "k", "e", "e", "s")
    assert sw.canon("cthdy") == ("e", "t", "e", "d", "y")
    assert sw.canon("@169;v") == ("@169;", "v")


def test_paper_transcription_has_32_lines_in_15_blocks(world):
    sw = world[0]
    blocks = sw.paper_blocks()
    assert len(blocks) == 15
    assert sum(len(lines) for _, lines in blocks) == 32


def test_rosetta_plant_is_found_among_other_programs(world):
    sw, grid, _, plant = world
    programs = [plant.program] + [grid.program(2, path, emit) for path, emit in CODES if (path, emit) != (plant.program.path, plant.program.emit)]
    rules = [r for r in sw.rules_for("merged") if r.kind in ("static", "char", "item")]
    hits = sw.search(grid, programs, rules, sw.LATIN, plant.target_groups, "merged", options())
    assert any(h.program.code == plant.program.code and h.rule.name == plant.rule.name and h.start == plant.start for h in hits)


def test_rosetta_stateless_wheel_cannot_write_the_inscription(world):
    sw, grid = world[:2]
    programs = [grid.program(ring, path, emit) for ring in (2, 4) for path, emit in CODES]
    static = [r for r in sw.rules_for("merged") if r.kind == "static"]
    for target in sw.TARGETS.values():
        assert not sw.search(grid, programs, static, sw.LATIN, sw.target_groups(target), "merged", options())


def test_parallel_plant_passes_and_a_foreign_line_does_not(world):
    sw, grid, _, plant = world
    sentence = plant.plain_lines[0] + plant.plain_lines[1]
    starts = [s for s in range(sw.FULL_TURNS) if s % 17 == plant.start % 17][:2]
    a, b = (sw.line_of(sw.encipher(grid, plant.program, plant.rule, plant.key, sentence, s, frozenset())) for s in starts)
    assert sw.shared_sequence(plant.program, plant.rule, a, b)
    other = plant.plain_lines[2] + plant.plain_lines[3]
    c = sw.line_of(sw.encipher(grid, plant.program, plant.rule, plant.key, other, starts[1], frozenset()))
    assert not sw.shared_sequence(plant.program, plant.rule, a, c)


def test_decoder_reads_the_plant_with_its_whole_key(world):
    sw, _, lang, plant = world
    decoded = sw.decode(plant.program, plant.rule, plant.key, plant.lines, lang, random.Random(1), 0)
    right = sum(x == y for t, s in zip(decoded.texts, plant.plain_lines) for x, y in zip(t, s))
    assert right >= 0.9 * sum(map(len, plant.plain_lines))
