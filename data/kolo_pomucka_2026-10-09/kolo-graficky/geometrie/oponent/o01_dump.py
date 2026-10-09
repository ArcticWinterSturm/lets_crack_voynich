"""
Opponent O1: the whole virtual wheel as it stands, ring by ring, with the angles of every item.
"""
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
    items = wheel.standing(name)
    print(name, len(items))
    for place, item in enumerate(items):
        print(f"  {place:3} {item.shown:12} {item.start:7.2f} {item.end:7.2f}  mid {item.middle:7.2f}  width {(item.end - item.start) % 360:5.2f}")
print(virtual.SPOKES)
import f57v_drawing as drawing
for row in drawing.ALONG:
    print(row)
print(reading.CENTRE)
