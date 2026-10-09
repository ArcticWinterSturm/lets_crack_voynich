"""
Play, nothing measured: what stands on rings 1, 3, 4 and on the row under every inscription of the centre of
f57v. An inscription written along the circle covers a span of angles; one written as a ray has the ray from
the centre through the middle of its ink and the axis of the word itself (where the word, prolonged, meets
the rings).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
ARCS = (("otodaram", 43.0, 70.6), ("oparairdly", 126.0, 155.0), ("olkeedal", 197.5, 225.5), ("otardaly", 252.0, 307.0))
RAYS = (("aralarar", 57.2, 59.6), ("okeely", 134.6, 142.7), ("ocfhor okear", 225.5, 236.2), ("arkaldy", 327.2, 316.6))
REACH = 2.5


def overlap(item: virtual.Standing, start: float, end: float) -> float:
    span = (end - start) % 360
    low = (item.start - start) % 360
    high = low + (item.end - item.start) % 360
    if low > span and high < 360:
        return 0.0
    if low > span:
        low -= 360
        high -= 360
    return max(0.0, min(high, span) - max(low, 0.0))


def under_arc(wheel: virtual.Wheel, start: float, end: float) -> None:
    middle = (start + (end - start) % 360 / 2) % 360
    for name in RINGS:
        found = []
        for item in wheel.standing(name):
            shared = overlap(item, start, end)
            if shared > 0:
                whole = (item.end - item.start) % 360
                mark = "" if shared >= whole - 0.05 else f"[{shared / whole:.0%}]"
                centre = "*" if item.covers(middle) else ""
                found.append(f"{item.shown}{centre}{mark}({item.start:.0f}-{item.end:.0f})")
        print(f"     {name[-1]}: {'  '.join(found)}")


def on_ray(wheel: virtual.Wheel, angle: float) -> str:
    out = []
    for name in RINGS:
        items = wheel.standing(name)
        covering = [item.shown for item in items if item.covers(angle)]
        if covering:
            out.append(f"{name[-1]}: {' '.join(covering)}")
            continue
        near = sorted(items, key=lambda item: virtual.apart(item.middle, angle))[:2]
        before = max((item for item in items if (angle - item.end) % 360 < 180), key=lambda item: -((angle - item.end) % 360))
        after = min((item for item in items if (item.start - angle) % 360 < 180), key=lambda item: (item.start - angle) % 360)
        out.append(f"{name[-1]}: ({before.shown} -{(angle - before.end) % 360:.1f} | +{(after.start - angle) % 360:.1f} {after.shown})")
    return "   ".join(out)


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    print("ARCS (item* stands under the middle of the arc, [n%] = part of the item under the arc)")
    for text, start, end in ARCS:
        print(f"  {text}  {start:.0f}-{end:.0f}, middle {(start + (end - start) / 2):.1f}")
        under_arc(wheel, start, end)
    print("\nRAYS")
    for text, ray, axis in RAYS:
        print(f"  {text}")
        print(f"     ray  {ray:6.1f}: {on_ray(wheel, ray)}")
        print(f"     axis {axis:6.1f}: {on_ray(wheel, axis)}")
        print(f"     opposite ray {(ray + 180) % 360:6.1f}: {on_ray(wheel, (ray + 180) % 360)}")


if __name__ == "__main__":
    main()
