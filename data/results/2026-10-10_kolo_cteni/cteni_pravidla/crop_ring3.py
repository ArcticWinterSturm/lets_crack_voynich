import sys

from PIL import Image

sys.path.insert(0, sys.argv[1])
from unwrap import unwrap

out = sys.argv[1]
wheel = Image.open("scans/f57v.jpg").convert("RGB")
for name, a0, a1, r0, r1 in (
    ("r3_daiin_otey_ofchey", 304.0, 343.5, 640, 760),
    ("r3_shes_od_okeeod", 343.0, 21.0, 640, 760),
    ("r3_lo_lkeeol_dkedar", 20.0, 66.0, 640, 760),
    ("r3_end_dal_172_daiin_aiin_otal_daro_v", 221.0, 300.0, 640, 760),
):
    strip = unwrap(wheel, a0, a1, r0, r1, 12.2)
    strip.resize((int(strip.width * 3.4), int(strip.height * 3.4)), Image.LANCZOS).save(f"{out}/{name}.jpg", quality=93)
    print(name, strip.size)
