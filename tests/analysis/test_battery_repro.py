"""
The battery is reproducible: two runs under ZL in two processes with different PYTHONHASHSEED give the same
analysis_results.toml to the last bit, everything but the time (box.result.differences). A draw that walks a set or
a dict of strings in hash order, or a stream shared across units in an order that is not fixed, fails here.

Integration: the light analyses that draw (nulls, plants), not the whole --fast battery; the whole one is run by
hand before a battery run is published (scripts/analysis/README.md).
"""

import os
import sys
import subprocess
from pathlib import Path

import pytest

from box import result

ROOT = Path(__file__).resolve().parents[2]
DRAWING = "bench_neighbours,qo_after_y_pages,word_start_ring"


def battery(into: Path, hash_seed: str) -> Path:
    environment = dict(os.environ, PYTHONHASHSEED=hash_seed, PYTHONPATH=str(ROOT / "scripts"))
    command = [sys.executable, str(ROOT / "scripts/analysis/run_all.py"), "--transcription", "zl", "--fast", "--only", DRAWING, "--results", str(into)]
    subprocess.run(command, cwd=ROOT / "data", env=environment, check=True, capture_output=True)
    (folder,) = into.glob("*_analysis_zl_canon")
    return folder / "analysis_results.toml"


@pytest.mark.integration
@pytest.mark.timeout(600)
def test_two_runs_under_other_hash_seeds_say_the_same(tmp_path):
    first = battery(tmp_path / "one", "1")
    second = battery(tmp_path / "two", "2")
    assert result.differences(first, second) == []
