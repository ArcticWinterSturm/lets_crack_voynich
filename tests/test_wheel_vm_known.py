"""
wheel_vm_known: the known text is the Pater noster and John 1 in the 17 classes, the searched space holds the true
program and every program one axis away, the random-words null keeps the lengths and the units, and a program's
cipher reads back at its drawn settings well above chance (scribe off, a cheap language).
"""

import sys
import random
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from box.plaintext import latin17  # noqa: E402
from box.wheel import readback  # noqa: E402
import wheel_vm_known as known  # noqa: E402
from box import control  # noqa: E402


class Flat:
    def p(self, unit: str) -> float:
        return 0.05


@pytest.fixture(scope="module")
def world():
    rng = np.random.default_rng(4)
    bigram = rng.random((17, 17)) + 0.05
    bigram /= bigram.sum(1, keepdims=True)
    unigram = rng.random(17) + 0.05
    unigram /= unigram.sum()
    lm = latin17.LatinModel(np.log2(unigram), np.log2(bigram), ((1, 0.2), (2, 0.3), (3, 0.3), (5, 0.2)), 1000, 1)
    return readback.World(lm, Flat(), readback.WheelTable.real(), None)


@pytest.fixture(scope="module")
def pool():
    return known.live_programs("B")


def test_the_plain_text_is_the_pater_noster_then_john_1():
    text = known.letters(known.known_plain())
    assert text.startswith("faternostercuiesincelissanctificetur")
    assert "infrincifioeratuerbumetuerbumeratafuddeum" in text
    assert len(text) > 1200


def test_the_space_holds_the_true_program_and_every_neighbour(pool):
    axes = pool[1234]
    space = known.subspace(axes, pool, 60, random.Random(1))
    keys = [tuple(sorted(a.items())) for a in space]
    assert space[0] == axes and len(space) == 60 and len(set(keys)) == 60
    near = [a for a in pool if known.distance(a, axes) == 1]
    assert all(a in space for a in near)
    with pytest.raises(ValueError, match="neighbours"):
        known.subspace(axes, pool, len(near), random.Random(1))


def test_a_cipher_reads_back_at_its_drawn_settings(world, pool):
    page = readback.Page.of_f66r()
    axes = pool[777]
    rng = random.Random(5)
    plain = [rng.randrange(17) for _ in range(6 * page.size)]
    setting = known.Setting(rng.randrange(17), [rng.randrange(68) for _ in page.lines], [rng.randrange(1, 4) for _ in page.words])
    spec = control.PlantSpec(phi=0.0, errors=0.0, foreign=0.0)
    written, taken = known.encrypt(world, page, axes, setting, plain, None, spec, rng)
    assert len(written) == page.size and sum(map(len, taken)) <= len(plain)
    cipher = page.with_lines(readback.laid_out(written, page))
    read = known.MachineShelf(world, world.real).read(cipher, axes, setting.origin, setting.beaks)
    assert latin17.letters_back(read, taken) > 2 * latin17.letters_back(read, taken[7:] + taken[:7])


def test_the_scribe_check_finds_a_changed_run_of_e_and_splits_its_line():
    import wheel_vm_known_scribe as scribe

    assert scribe.final_e_run(("o", "k", "e", "e")) == 2 and scribe.final_e_run(("e", "d")) == 0
    page = readback.Page([[frozenset({("o",)})] * 3, [frozenset({("o",)})] * 2], [0, 1], ["o", "o"], [[0], [1]])
    before, after = scribe.split_at_first_change(page, [False, True, False, False, False])
    assert before == [0, 3, 4] and after == [2]


def test_the_overlap_check_reads_the_written_truth(tmp_path, monkeypatch):
    import wheel_vm_known_scribe as scribe

    run = tmp_path / "run.txt"
    run.write_text("x\nphase C: true program discs 12|34, step align word, count e turn, direction -1\n    unit letter\n  drawn: start of the alphabet 5; B per line 53 39 9\n  marker count per word (where the scribe chooses it): 3231\n")
    monkeypatch.setattr(scribe, "KNOWN_RUN", run)
    axes, setting = scribe.written_truth("C")
    assert axes == {"discs": "12|34", "step": "align word", "count": "e turn", "direction": -1}
    assert setting == known.Setting(5, [53, 39, 9], [3, 2, 3, 1])
    with pytest.raises(ValueError, match="no line"):
        scribe.written_truth("B")
