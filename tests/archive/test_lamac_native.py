import os
import sys
import json
import random
import hashlib
import subprocess
from pathlib import Path

import pytest

import build_native
import lamac_native
import lamac_native_lib

needs_native = pytest.mark.skipif(lamac_native.LIB is None, reason=lamac_native.BACKEND)
SCRIPTS = Path(lamac_native.__file__).parent


def test_the_build_is_of_the_current_source():
    assert hashlib.sha256(lamac_native.SOURCE.read_bytes()).hexdigest() == lamac_native_lib.SOURCE_SHA256
    assert set(lamac_native_lib.LIBRARIES) == {"aarch64", "x86_64"}


def test_voynich_native_0_forces_python():
    code = "import lamac_native; print(lamac_native.LIB is None, lamac_native.BACKEND)"
    out = subprocess.run([sys.executable, "-c", code], cwd=SCRIPTS, env=dict(os.environ, VOYNICH_NATIVE="0"), capture_output=True, text=True, check=True).stdout
    assert out.strip() == "True python (VOYNICH_NATIVE=0)"


def test_a_stale_source_or_a_bad_hash_falls_back_to_python(monkeypatch, tmp_path):
    monkeypatch.delenv("VOYNICH_NATIVE", raising=False)
    changed = tmp_path / "lamac_native.c"
    changed.write_text("/* not the source of the build */")
    monkeypatch.setattr(lamac_native, "SOURCE", changed)
    lib, backend = lamac_native.load()
    assert lib is None and "changed since the build" in backend

    monkeypatch.setattr(lamac_native, "SOURCE", tmp_path / "missing.c")
    tampered = {arch: dict(entry, sha256="0" * 64) for arch, entry in lamac_native_lib.LIBRARIES.items()}
    monkeypatch.setattr(lamac_native_lib, "LIBRARIES", tampered)
    lib, backend = lamac_native.load()
    assert lib is None and "does not match" in backend


@pytest.mark.integration
@needs_native
@pytest.mark.parametrize("variant", build_native.VARIANTS, ids=lambda v: v["label"])
def test_native_scorer_matches_python(variant):
    """Two alphabets (ofr with the glyphs as read, latin with ch/cXh as e-strings), turns per state and per page, one key."""
    case = build_native.make_case(variant)
    got = lamac_native.replay(case)
    assert len(got["totals"]) == len(case["oracle"])
    for native, python in zip(got["totals"], case["oracle"]):
        assert abs(native - python) < 1e-9


@pytest.mark.integration
@needs_native
def test_chain_in_chunks_is_the_chain_in_one_go():
    spec = build_native.make_case(build_native.VARIANTS[1])["spec"]
    whole, pieces = lamac_native.Annealer(spec), lamac_native.Annealer(spec)
    whole.run(0, 6000, 6000)
    for m in range(0, 6000, 700):
        pieces.run(m, min(6000, m + 700), 6000)
    assert (whole.key(), whole.turns(), whole.total_bits, whole.best(), whole.rng_state()) == (pieces.key(), pieces.turns(), pieces.total_bits, pieces.best(), pieces.rng_state())


@needs_native
def test_native_total_is_python_full_recount_after_a_chain():
    """After an annealing the incremental total is the Python scorer's recount of the same key and turns."""
    case = build_native.make_case(build_native.VARIANTS[0])
    annealer = lamac_native.Annealer(case["spec"])
    annealer.run(0, 15000, 15000)
    assert abs(annealer.full_bits() - annealer.total_bits) < 1e-6
    best_turns, best_key = annealer.best()
    assert abs(annealer.best_bits * annealer.n - recount(case["spec"], best_turns, best_key)) < 1e-6


def recount(spec: dict, turns: list[int], key: dict) -> float:
    """The Python total of a spec's text under turns and key: the same stream through lamac.Scorer's prices."""
    symbols = spec["symbols"]
    out = []
    for i in range(spec["n"]):
        z = spec["out_sym"][i * lamac_native.TURNS + turns[spec["states"][i]]]
        out.append(key[symbols[z]] if z < len(symbols) else "")
    letters, logp = spec["letters"], spec["logp"]
    none, size = len(letters), len(letters) + 1
    stream = [letters.index(c) for o in out for c in o]
    bits = 0.0
    for k, c in enumerate(stream):
        a = stream[k - 2] if k >= 2 else none
        b = stream[k - 1] if k >= 1 else none
        bits += logp[(a * size + b) * len(letters) + c]
    bits += spec["drop_cost"] * sum(1 for o in out if not o)
    bits += sum(spec["cell_unit"] * (1 if not v else len(v) - 1) for v in key.values())
    return bits


@needs_native
def test_a_device_output_that_writes_nothing_is_an_empty_position():
    """An item that writes nothing (a void output) costs a drop and no cell, never proposed as a key entry."""
    spec = build_native.make_case(build_native.VARIANTS[0])["spec"]
    void = len(spec["symbols"])
    rng = random.Random(4)
    out_sym = list(spec["out_sym"])
    for i in rng.sample(range(spec["n"]), spec["n"] // 10):
        out_sym[i * lamac_native.TURNS:(i + 1) * lamac_native.TURNS] = [void] * lamac_native.TURNS
    spec = dict(spec, out_sym=out_sym)
    annealer = lamac_native.Annealer(spec)
    assert abs(annealer.total_bits - recount(spec, spec["turns"], spec["key"])) < 1e-6
    annealer.run(0, 8000, 8000)
    assert abs(annealer.full_bits() - annealer.total_bits) < 1e-6
    assert abs(annealer.total_bits - recount(spec, annealer.turns(), annealer.key())) < 1e-6


@pytest.mark.slow
@pytest.mark.parametrize("native", ["1", "0"])
def test_control_of_the_theory_gives_the_key_back(native, tmp_path):
    """The control of lamac_teorie (o2 v13 page, 6 pages, ofr, control text seed 5): 13 of 17 letters or more."""
    if native == "1" and lamac_native.LIB is None:
        pytest.skip(lamac_native.BACKEND)
    checkpoint = tmp_path / "kontrola.json"
    args = ["--open", "2", "--out", "13", "--state", "page", "--sample", "6", "--lang", "ofr", "--moves", "75000",
            "--phase", "kontrola:states", "--seed", "0", "--checkpoint", str(checkpoint), "--status-dir", str(tmp_path)]
    env = dict(os.environ, VOYNICH_NATIVE=native, VOYNICH_OFFLINE="1", PYTHONPATH=str(SCRIPTS))
    out = subprocess.run([sys.executable, str(SCRIPTS / "lamac_teorie.py"), *args], env=env, capture_output=True, text=True, check=True).stdout
    assert ("anneal backend: native" in out) == (native == "1")
    back = json.loads(checkpoint.read_text())["done"]["kontrola:states"]["key_back"]
    assert back["letters_of"] == 17
    assert back["letters_right"] >= 13
    assert back["turns_right"] == back["turns_of"]
