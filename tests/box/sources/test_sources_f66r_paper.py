"""
f66r blocks by the paper load in a fresh `python -c` started in scripts/, where scripts/ is on sys.path only as "".

box.sources reads inside paths.in_data() (chdir to data/); an import first done there resolves the entry "" of
sys.path against data/, where data/pool/ (the outputs of the pool) shadows the package scripts/pool as a namespace
package: `from pool.lamac_api import ...` in box.job failed with ModuleNotFoundError. In-process the conftest puts the
absolute scripts/ on sys.path, which hides it; hence the subprocess.
"""

import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PROBE = "from box.sources import f66r; print(len(f66r.blocks(by='paper')))"


def test_f66r_paper_blocks_load_from_scripts_dir():
    done = subprocess.run([sys.executable, "-c", PROBE], cwd=ROOT / "scripts", env={"VOYNICH_OFFLINE": "1"}, capture_output=True, text=True, timeout=25)

    assert done.returncode == 0, done.stderr[-2000:]
    assert int(done.stdout.split()[-1]) > 0
