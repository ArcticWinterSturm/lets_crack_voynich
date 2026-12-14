"""Locate the reader and historical project modules for the standalone tools."""
import os
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
DATA=HERE.parents[1]
# Use the same historical modules when called directly outside data/.
def setup():
    os.chdir(DATA)
    sys.dont_write_bytecode=True
    deps="outgoing length cutstep estep clear classes qoty join echo epicycle".split()
    legacy=HERE.parent/"2026-12-13_astra"
    sys.path[1:1]=[str(HERE.parent/("2026-12-14_"+s)) for s in deps]+[
        str(legacy/("2026-12-13_"+s)) for s in ("delta","phase","motion")]+[str(DATA.parent/"scripts")]
