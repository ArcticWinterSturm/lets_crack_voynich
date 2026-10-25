import os
import sys
import random
import hashlib
import subprocess
from pathlib import Path

import pytest

import native_sieve
import native_sieve_lib

needs_native = pytest.mark.skipif(native_sieve.LIB is None, reason=native_sieve.BACKEND)
SCRIPTS = Path(native_sieve.__file__).parent
DATA = SCRIPTS.parent / "data"


def test_the_build_is_of_the_current_source():
    assert hashlib.sha256(native_sieve.SOURCE.read_bytes()).hexdigest() == native_sieve_lib.SOURCE_SHA256
    assert set(native_sieve_lib.LIBRARIES) == {"aarch64", "x86_64"}


def test_voynich_native_0_forces_python():
    code = "import native_sieve; print(native_sieve.LIB is None, native_sieve.BACKEND)"
    out = subprocess.run([sys.executable, "-c", code], cwd=SCRIPTS, env=dict(os.environ, VOYNICH_NATIVE="0"), capture_output=True, text=True, check=True).stdout
    assert out.strip() == "True python (VOYNICH_NATIVE=0)"


def test_a_stale_source_or_a_bad_hash_falls_back_to_python(monkeypatch, tmp_path):
    monkeypatch.delenv("VOYNICH_NATIVE", raising=False)
    changed = tmp_path / "native_sieve.c"
    changed.write_text("/* not the source of the build */")
    monkeypatch.setattr(native_sieve, "SOURCE", changed)
    lib, backend = native_sieve.load()
    assert lib is None and "changed since the build" in backend

    monkeypatch.setattr(native_sieve, "SOURCE", tmp_path / "missing.c")
    tampered = {arch: dict(entry, sha256="0" * 64) for arch, entry in native_sieve_lib.LIBRARIES.items()}
    monkeypatch.setattr(native_sieve_lib, "LIBRARIES", tampered)
    lib, backend = native_sieve.load()
    assert lib is None and "does not match" in backend


def test_an_unverified_architecture_runs_python_unless_forced(monkeypatch):
    monkeypatch.delenv("VOYNICH_NATIVE", raising=False)
    monkeypatch.setattr(native_sieve, "VERIFIED", ())
    lib, backend = native_sieve.load()
    assert lib is None and "not verified" in backend
    lib, backend = native_sieve.load(force=True)
    assert (lib is None) == (native_sieve.LIB is None)


@needs_native
def test_the_generator_is_cpythons():
    r = random.Random(11)
    for n in (1, 2, 3, 17, 100, 2**31 - 1, 2**32 - 1):
        expected = random.Random()
        expected.setstate(r.getstate())
        lengths = [n % 50 + 1, 7, 1, 0]
        for length in lengths:
            for m in range(length, 1, -1):
                expected._randbelow(m)
        native_sieve.burn(r, lengths)
        assert r.getstate() == expected.getstate()


@needs_native
def test_a_text_and_its_measures_are_the_pythons(monkeypatch):
    import sieve_pool as sp
    import sieve_axes as sx
    import sieve_targets as st

    monkeypatch.chdir(DATA)
    space = sp.Space("l2x")
    kept = sp.kept_conditions()
    pick = random.Random(3)
    for _ in range(2):
        core = space.core_at(pick.randrange(space.size))
        device = sp.device_of(core.program)
        scribe = sx.SCRIBES[pick.randrange(len(sx.SCRIBES))]
        group = sx.sg.LANGUAGES[pick.randrange(9)]
        got = []
        for active in (False, True):
            monkeypatch.setattr(native_sieve, "ACTIVE", active)
            r = random.Random(9)
            pages, lost = sx.generate(device, core, scribe, group, 0.32, r, "1")
            lazy = st.Lazy(pages, r, set(kept) | {"M1"})
            values = {c: lazy.value(c) for c in ("M27h", "M11", "M9e", "M14b", "M28", "M3y", "M2", "M1", "M3a", "M9a", "M27x") if c in kept or c == "M1"}
            lazy.finish()
            got.append((pages, lost, values, r.getstate()))
        assert native_sieve.same(got[0][:3], got[1][:3]), str(core)
        assert got[0][3] == got[1][3]


@needs_native
def test_the_readback_is_the_pythons(monkeypatch):
    import sieve_pool as sp
    import sieve_axes as sx

    monkeypatch.chdir(DATA)
    space = sp.Space("l2x")
    pick = random.Random(41)
    for _ in range(3):
        index = pick.randrange(space.size)
        core = space.core_at(index)
        device = sp.device_of(core.program)
        got = []
        for active in (False, True):
            monkeypatch.setattr(native_sieve, "ACTIVE", active)
            got.append(sx.readback(device, core, "latin", index, pages=6))
        assert got[0] == got[1], str(core)


@needs_native
def test_every_null_kind_and_a_folded_key_are_the_pythons(monkeypatch):
    """The neutral nulls (inside, word, seamword) at a high F, cell any and one; the readback of a key on 10 cells."""
    import sieve_pool as sp
    import sieve_axes as sx

    monkeypatch.chdir(DATA)
    P = sx.sg.Program
    cores = [sx.Core(P((3, "item"), (), (1, "arc")), "letter", 2, "one"), sx.Core(P((1, "item"), (), (1, "spoke")), "word", 3, "any", "free", "char", "input")]
    for core in cores:
        device = sp.device_of(core.program)
        for null in sx.NULLS:
            scribe = sx.Scribe("group", null, "update", "prefix_o_next", "word_last", "state")
            got = []
            for active in (False, True):
                monkeypatch.setattr(native_sieve, "ACTIVE", active)
                r = random.Random(11)
                pages, lost = sx.generate(device, core, scribe, "latin", 0.5, r, "2")
                got.append((pages, lost, r.getstate()))
            assert native_sieve.same(got[0][:2], got[1][:2]), f"{core} {null}"
            assert got[0][2] == got[1][2]
    folded = sx.Core(P((3, "sign"), (), (3, "spoke")), "page", 0, "any", "free", "line", "input")
    device = sp.device_of(folded.program)
    got = []
    for active in (False, True):
        monkeypatch.setattr(native_sieve, "ACTIVE", active)
        got.append(sx.readback(device, folded, "latin", 12345, pages=6))
    assert got[0] == got[1]
    assert got[0]["amb2"] > sx.TAU, "19 letters on 10 cells must not read back"


@needs_native
def test_a_shrunk_alphabet_is_the_pythons(monkeypatch):
    """merge and drop fitted to the row (16 cells) and to ring 3 by sign (10): the text and the readback in C and Python."""
    import sieve_pool as sp
    import sieve_axes as sx

    monkeypatch.chdir(DATA)
    P = sx.sg.Program
    for base in (sx.Core(P((2, "item"), (), (2, "spoke")), "letter", 2, "one", "inscriptions", "word", "output"), sx.Core(P((3, "sign"), (), (3, "spoke")), "page", 0, "any", "free", "line", "input")):
        device = sp.device_of(base.program)
        for alphabet in ("merge", "drop"):
            core = sx.dataclasses.replace(base, alphabet=alphabet)
            got = []
            for active in (False, True):
                monkeypatch.setattr(native_sieve, "ACTIVE", active)
                r = random.Random(13)
                pages, lost = sx.generate(device, core, sx.Scribe("letter", "word", "update", "none", "none", "state"), "mhg", 0.32, r, "1")
                got.append((pages, lost, r.getstate(), sx.readback(device, core, "latin", 777, pages=6)))
            assert native_sieve.same(got[0][:2], got[1][:2]), str(core)
            assert got[0][2:] == got[1][2:], str(core)


@needs_native
def test_long_words_at_the_top_of_the_f_grid_are_the_pythons(monkeypatch):
    """Inside nulls at the highest F with a unit of syllables or words: the symbol buffer grows (error 3 until 25 Oct 2026)."""
    import sieve_pool as sp
    import sieve_axes as sx

    monkeypatch.chdir(DATA)
    core = sx.Core(sx.sg.Program((1, "item"), (), (1, "spoke")), "none", 0, "any")
    device = sp.device_of(core.program)
    for unit in ("syllable", "word"):
        scribe = sx.Scribe(unit, "inside", "update", "none", "none", "state")
        got = []
        for active in (False, True):
            monkeypatch.setattr(native_sieve, "ACTIVE", active)
            r = random.Random(3)
            pages, lost = sx.generate(device, core, scribe, "latin", max(sx.AXIS_F), r, "2")
            got.append((pages, lost, r.getstate()))
        assert native_sieve.same(got[0][:2], got[1][:2]), unit
        assert got[0][2] == got[1][2]
