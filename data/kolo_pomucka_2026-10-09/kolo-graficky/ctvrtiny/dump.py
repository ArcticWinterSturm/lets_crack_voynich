import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib

made = kvlib.wheel()
print("bounds", [round(b, 2) for b in kvlib.bounds(made)])
for name in kvlib.RINGS:
    print("==", name)
    for item in made.standing(name):
        print(f"  {item.shown:12s} {item.start:7.2f} {item.end:7.2f}  mid {item.middle:7.2f}")
print("== table 17 x 4 by span of each place")
for place, low, high in kvlib.cells(made):
    r1 = kvlib.under(made, "prstenec1", low, high)
    r3 = kvlib.under(made, "prstenec3", low, high)
    r4 = kvlib.under(made, "prstenec4", low, high)
    print(f"Q{place.quarter} {place.place:2d} {place.sign:5s} {low:6.1f}-{high:6.1f} | 1: {' '.join(r1):22s} | 3: {' '.join(r3):18s} | 4: {' '.join(r4)}")
