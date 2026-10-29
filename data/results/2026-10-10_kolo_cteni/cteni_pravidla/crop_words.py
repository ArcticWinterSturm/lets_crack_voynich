import sys
from PIL import Image

out = sys.argv[1]
im = Image.open("scans/f66r.jpg")
boxes = {
    "w6_7_shddy_ypches": (1270, 290, 1680, 410),
    "w8_cholpchd": (1640, 290, 1960, 410),
    "w9_okedals": (1930, 290, 2230, 420),
    "w3_5_opchedy_chap_chefchy": (700, 270, 1300, 400),
}
for name, box in boxes.items():
    c = im.crop(box)
    c = c.resize((int(c.width * 4), int(c.height * 4)), Image.LANCZOS)
    c.save(f"{out}/word_{name}.jpg", quality=92)
    print(name, c.size)
