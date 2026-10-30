"""
Parity of box.score.floor with the floors' printouts of 29 Oct 2026 (before phase 2 merged the three floors): the
floor run on the existing checkpoints with box.sources.fingerprint pinned to their recorded sources must print the
same lines but for the registration's time and sha (tools.refaktor.floor_parity). Needs the checkpoints of waves 2e
and 3d (data/checkpoints, ~4 min each); skipped where they are not.
"""

import sys
import subprocess
from pathlib import Path

import pytest

from tools.refaktor import floor_parity

DATA = Path(__file__).resolve().parents[3] / "data"
WAVES = {
    "2e": ("geo_readback2_floor.py", "2aq4", "geo_readback2e_2aq_", "results/2026-10-29_geo_readback2e/geo_readback2e_run.txt"),
    "3d": ("geo_readback3_floor.py", "3aq4", "geo_readback3d_3aq_", "results/2026-10-29_geo_readback3d/geo_readback3d_run.txt"),
}


@pytest.mark.integration
@pytest.mark.timeout(500)
@pytest.mark.parametrize("wave", sorted(WAVES))
def test_the_merged_floor_prints_what_the_floor_of_29_oct_printed(wave):
    script, space, prefix, before = WAVES[wave]
    checkpoints = sorted(str(p) for p in (DATA / "checkpoints").glob(f"{prefix}*.json"))
    if not checkpoints or not (DATA / before).exists():
        pytest.skip(f"no checkpoints of {wave} or no printout of 29 Oct here")

    command = [sys.executable, "-m", "tools.refaktor.floor_parity", "run", "--pin-from", checkpoints[0], str(DATA.parent / "scripts" / script), "--space", space, *checkpoints]
    after = subprocess.run(command, cwd=DATA, env={"PYTHONPATH": str(DATA.parent / "scripts"), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True, check=True).stdout
    same, differ = floor_parity.compare((DATA / before).read_text().splitlines(), after.splitlines())
    assert differ == [] and same > 1000
