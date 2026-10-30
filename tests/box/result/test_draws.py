import sys
import subprocess
from pathlib import Path

from box.result.draws import stream

SCRIPTS = Path(__file__).resolve().parents[3] / "scripts"


def test_a_unit_draws_alike_whatever_ran_before_it():
    first = [stream(7, "hand 2").random() for _ in range(3)]
    stream(7, "hand 1").random()
    assert [stream(7, "hand 2").random() for _ in range(3)] == first


def test_units_and_seeds_draw_apart():
    assert stream(7, "hand 1").random() != stream(7, "hand 2").random()
    assert stream(7, "hand 1").random() != stream(8, "hand 1").random()


def test_the_stream_is_the_same_in_another_process():
    code = "from box.result.draws import stream; print(stream(25, 'latin', 3).random())"
    runs = {subprocess.run([sys.executable, "-c", code], env={"PYTHONPATH": str(SCRIPTS), "PYTHONHASHSEED": seed}, capture_output=True, text=True, check=True).stdout for seed in ("1", "2")}
    assert len(runs) == 1


def test_the_numpy_generator_of_a_unit_draws_alike():
    from box.result.draws import generator

    assert generator(7, "hand 2").random(3).tolist() == generator(7, "hand 2").random(3).tolist()
    assert generator(7, "hand 1").random() != generator(7, "hand 2").random()
