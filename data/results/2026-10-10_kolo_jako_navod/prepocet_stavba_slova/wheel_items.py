"""
The wheel of f57v as the project reads it: every item of rings 1, 3, 4 and of the row with its angles,
written to wheel_items.json for the other scripts of this recount.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

OUT = Path(sys.argv[1])


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    found = {}
    for name in ("prstenec1", virtual.ROW, "prstenec3", "prstenec4"):
        items = wheel.standing(name)
        print(name, len(items), [a for a in dir(items[0]) if not a.startswith("_")])
        found[name] = [{"text": item.text, "shown": item.shown, "start": item.start, "middle": item.middle, "end": item.end} for item in items]
        print(" ".join(f"{item.shown}@{item.middle:.1f}" for item in items))
    OUT.write_text(json.dumps(found, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
