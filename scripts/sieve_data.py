"""
The sieve's data as JSON in the code bundle: scripts/<name>.json beside the deployed scripts (lamac.bundle_file), so a
pool job and a try (whose main script runs from /tmp) find it. Names: sieve_targets (sieve_targets.py); sieve_check,
sieve_check3, sieve_check3_axes, sieve_check3_marker, sieve_check3_seam, sieve_pool_check (the conditions a check
kept); sieve_pilot_survivors, sieve_seam_survivors, sieve_marker_survivors (lines a later stage reads). Written by
put() in a local run; commit and deploy to reach the pool.
"""

import json
from pathlib import Path

import lamac


def load(name: str):
    """The data `name`; FileNotFoundError (lamac.bundle_file) when it is not deployed."""
    return json.loads(lamac.bundle_file(f"{name}.json").read_text())


def put(name: str, value) -> None:
    path = Path(lamac.__file__).resolve().parent / f"{name}.json"
    path.write_text(json.dumps(value, indent=1, ensure_ascii=False) + "\n")
