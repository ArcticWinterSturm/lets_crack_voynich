import sys

import numpy as np
from PIL import Image

sys.path.insert(0, sys.argv[1])
from unwrap import unwrap

out = sys.argv[1]
leaf = Image.open("scans/f66r.jpg")
c = leaf.crop((720, 275, 960, 400))
c.resize((c.width * 6, c.height * 6), Image.LANCZOS).save(f"{out}/third_leaf_opchedy.jpg", quality=93)
c = leaf.crop((455, 300, 700, 400))
c.resize((c.width * 6, c.height * 6), Image.LANCZOS).save(f"{out}/second_leaf_oteedy.jpg", quality=93)
wheel = Image.open("scans/f57v.jpg").convert("RGB")
for name, a0, a1 in (("ofchey", 327.5, 343.5), ("otey", 315.0, 327.5), ("shes_o_d", 343.0, 6.0)):
    strip = unwrap(wheel, a0, a1, 640, 760, 48)
    strip.resize((int(strip.width * 1.8), int(strip.height * 1.8)), Image.LANCZOS).save(f"{out}/third_ring_{name}.jpg", quality=93)
    print(name, strip.size)
