"""
The items of the wheel of f57v with their angles, as the project reads them, and the inscriptions of the
centre; written to wheel_items.json for the other scripts of this second count.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import json
import f57v_drawing as drawing
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path

OUT = Path(__file__).with_name("wheel_items.json")


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    rings = {}
    for name in ("prstenec1", virtual.ROW, "prstenec3", "prstenec4"):
        rings[name] = [{"text": item.text, "start": round(item.start, 2), "end": round(item.end, 2), "doubted": item.doubted} for item in wheel.standing(name)]
        print(f"== {name}: {len(rings[name])} items")
        for place, item in enumerate(rings[name]):
            print(f"{place:3} {item['text']:10} {item['start']:7.2f} {item['end']:7.2f}{' ?' if item['doubted'] else ''}")

    print("== centre, along the circle (drawing.ALONG)")
    arcs = []
    for row in drawing.ALONG:
        print(row)
        arcs.append({"text": reading.CENTRE.get(row[0], row[0]), "start": row[1], "end": row[2], "rest": [str(x) for x in row[3:]]})

    print("== centre, spokes (virtual.SPOKES)", virtual.SPOKES)
    print("== reading.CENTRE", reading.CENTRE)
    OUT.write_text(json.dumps({"rings": rings, "arcs": arcs, "spokes": virtual.SPOKES}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
