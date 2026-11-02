"""
geo_readback: the foreign-unit likelihood, the key read off the signs, and (integration) that the reading finds the
machine that wrote a clean plant.
"""

import sys
import random
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import shlex
import lamac_queue
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result
from bruteforcers.geo_readback import geo_readback as g


class Flat:
    def p(self, unit: str) -> float:
        return 0.1


def test_with_foreign_needs_the_core_in_order_and_last():
    assert readback.with_foreign(("o", "d"), ("o", "d"), 0.0, Flat()) == pytest.approx(1 / 0.1**2)
    assert readback.with_foreign(("o", "x", "d"), ("o", "d"), 0.0, Flat()) == 0.0
    assert readback.with_foreign(("d", "o"), ("o", "d"), 0.5, Flat()) == 0.0
    assert readback.with_foreign(("o", "d", "x"), ("o", "d"), 0.5, Flat()) == 0.0
    inserted = readback.with_foreign(("o", "x", "d"), ("o", "d"), 0.5, Flat())
    assert inserted == pytest.approx(0.5 / 0.1 * 0.5 * 0.5 / 0.1)


def test_signs_set_their_own_line_by_place():
    page = readback.Page.of_f66r()
    real = readback.WheelTable.real()
    reset, turn, origin = page.events(real, readback.Member("12|34", "line", "place", "next", 1))
    assert reset[0] == real.place_of("y") == 14
    assert reset[page.line_start[1]] == 0
    assert (turn == 0).all() and (origin == 0).all()
    assert page.row_sign[2] == "s" and reset[page.line_start[page.line_row.index(2)]] == real.place_of("s") == 11
    unknown = page.line_row.index(3)
    assert page.row_sign[3] == "sh" and reset[page.line_start[unknown]] == -1


def test_shift_moves_the_beak_by_the_step_in_the_sense_of_the_discs():
    mass = g.np.zeros((len(readback.MEMBERS), readback.NPOS, latin17.NPLACE), dtype=g.np.float32)
    mass[:, 5, 2] = 1
    moved = readback.shifted(mass, "letter", None, 0)
    assert moved[0, 8, 2] == 1 and moved[-1, 2, 2] == 1


def test_every_job_line_runs_geo_readback_under_its_own_name():
    data = Path(__file__).resolve().parents[1] / "data"
    lines = (data / "geo_readback_jobs.txt").read_text().splitlines() + (data / "geo_readback_manuscript_jobs.txt").read_text().splitlines()
    names = []
    for line in lines:
        job = shlex.split(line)
        assert lamac_queue.SCRIPTS[job[0]] == "bruteforcers/geo_readback/geo_readback.py"
        assert job[1] in ("run", "beside")
        names.append(lamac_queue.job_name(job))
        assert names[-1] == job[job.index("--job") + 1]
    searches = sum(1 + sum(draws for _, draws in plan) for plan in g.NULL_PLAN.values())
    assert len(set(names)) == len(names) and sum(len(shlex.split(line)) - 7 for line in lines if " run " in line) == searches


@pytest.mark.integration
def test_reading_finds_the_key_of_a_clean_plant():
    page = readback.Page.of_f66r()
    world = readback.World.build()
    batch = readback.Batch("verbose", "thread", "after", "one")
    member = readback.Member("12|34", "line", "place", "next", 1)
    rng = random.Random(1)
    column = page.with_signs([rng.choice(page.row_sign) for _ in page.row_sign])
    plain = [(x,) for x in world.lm.letters_of(latin17.PLANT_TEXT, page.size)]
    text = column.with_lines(readback.laid_out(readback.forward(column, world.real, readback.Machine(batch, member), plain), column))
    total, _ = readback.Reader(world, search_result.TOL, type("Quiet", (), {"advance": lambda *a: None})()).run_batch(text, world.real, batch)
    k = readback.MEMBERS.index(member)
    assert (total > total[k]).sum() == 0
