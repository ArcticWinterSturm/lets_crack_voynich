import os
import sys
import random
import hashlib
import subprocess
from pathlib import Path

import pytest

import word_link as wl
import sieve_axes as sx
import sieve_grammar as sg
import inverse_sieve as inv
import inverse_native
import inverse_native_lib

needs_native = pytest.mark.skipif(inverse_native.LIB is None, reason=inverse_native.BACKEND)
SCRIPTS = Path(inverse_native.__file__).parent
ROW = sg.Program((2, "item"), (), (2, "spoke"))


def test_the_build_is_of_the_current_source():
    assert hashlib.sha256(inverse_native.SOURCE.read_bytes()).hexdigest() == inverse_native_lib.SOURCE_SHA256
    assert set(inverse_native_lib.LIBRARIES) == {"aarch64", "x86_64"}


def test_voynich_native_0_forces_python():
    code = "import inverse_native; print(inverse_native.LIB is None, inverse_native.BACKEND)"
    out = subprocess.run([sys.executable, "-c", code], cwd=SCRIPTS, env=dict(os.environ, VOYNICH_NATIVE="0"), capture_output=True, text=True, check=True).stdout
    assert out.strip() == "True python (VOYNICH_NATIVE=0)"


def test_mi_is_word_links_mi():
    rng = random.Random(1)
    lines = [[tuple(rng.randrange(4) for _ in range(rng.randrange(1, 4))) if rng.random() > 0.1 else None for _ in range(8)] for _ in range(30)]
    keys = []
    segments = []
    for run in wl.split_lines(lines):
        segments.append((len(keys), len(keys) + len(run)))
        keys += [inv.word_key(w) for w in run]
    rank = {k: i for i, k in enumerate(sorted(set(keys)))}
    ours = inv.plug_in_mi([rank[k] for k in keys], segments)
    theirs = wl.mutual_information(wl.neighbour_pairs(wl.tokens_of(wl.split_lines(lines), "word")))
    assert ours == pytest.approx(theirs, abs=1e-12)


def short_text(core: sx.Core, group: str, seed: int) -> inv.Text:
    return inv.Text(inv.plant_text(core, sx.Scribe("word"), group, seed, 2))


@needs_native
@pytest.mark.parametrize("core", [
    sx.Core(ROW, "word", 3),
    sx.Core(ROW, "letter", 2, "one", "inscriptions", "char", "input"),
    sx.Core(sg.Program((3, "item"), (), (1, "arc")), "autokey", 3, "one"),
    sx.Core(ROW, "prevword", 1, "beak", "hands", "line", "both"),
    sx.Core(ROW, "letter/w1-k", 5, "any", "views", "word", "output"),
])
@pytest.mark.parametrize("marker", [("none", "state"), ("word_first", "pseudorandom"), ("line_first", "state")])
def test_native_and_python_give_the_same_numbers(core, marker):
    text = short_text(core, "latin", 4)
    reader = inv.Reader(core, marker)
    assert inv.measure(reader, text, seed=2, native=True) == inv.measure(reader, text, seed=2, native=False)


def test_the_true_machine_covers_its_plant_better_than_other_rules():
    program = sg.Program((3, "item"), (), (1, "arc"))
    core = sx.Core(program, "word", 3, "one")
    text = short_text(core, "latin", 7)
    true = inv.measure(inv.Reader(core), text, seed=1)["cover"]
    for driver, step in (("word", 8), ("letter", 3), ("prevword", 3)):
        assert inv.measure(inv.Reader(sx.Core(program, driver, step, "one")), text, seed=1)["cover"] < true - 0.2
