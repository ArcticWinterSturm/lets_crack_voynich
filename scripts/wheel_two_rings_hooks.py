"""
The narrowed test of two rings (wheel_two_rings.py, FAKTA I80) run over with the three hooks of ring 4
that the transliteration reads s read r, as one shape with the hooks it reads r (FAKTA I79). Nothing of the
test is changed but the reading of the wheel.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/wheel_two_rings_hooks.py > wheel_two_rings_hooks_run.txt
"""

from __future__ import annotations

import sys
import dataclasses
import wheel_two_rings as test


def main() -> None:
    read = test.read_wheel

    def with_hooks_as_r() -> dict:
        rings = read()
        ring = rings[test.FOURTH]
        tokens = type(ring.tokens)(("r",) if token == ("s",) else token for token in ring.tokens)
        changed = sum(1 for old, new in zip(ring.tokens, tokens) if old != new)
        print(f"Čtvrtý prstenec s háčky čtenými jako `r`: změněno {changed} položek.\n")
        rings[test.FOURTH] = dataclasses.replace(ring, tokens=tokens)
        return rings

    test.read_wheel = with_hooks_as_r
    sys.argv = sys.argv[:1]
    test.main()


if __name__ == "__main__":
    main()
