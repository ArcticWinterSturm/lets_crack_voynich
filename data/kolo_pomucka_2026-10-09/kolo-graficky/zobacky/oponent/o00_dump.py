"""
Opponent: every item of the four rings of f57v with its angles, as drawn.
"""

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
    print(f"== {name}")
    for place, item in enumerate(wheel.standing(name)):
        print(f"{place:>3} {item.shown:<10} {item.start:7.2f} {item.end:7.2f} mid {item.middle:7.2f}")
