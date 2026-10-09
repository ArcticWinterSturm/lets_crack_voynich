"""
Smoke test of the environment: builds the wheel and prints the counts of items per ring and the scan sizes.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
        items = wheel.standing(name)
        print(name, len(items), " ".join(item.shown for item in items))
    print("centre", turntable.CENTRE)
    for page in ("f57v", "f66r", "f49v"):
        print(page, Image.open(f"scans/{page}.jpg").size)


if __name__ == "__main__":
    main()
