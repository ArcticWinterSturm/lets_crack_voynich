import sys
from PIL import Image

out = sys.argv[1]
im = Image.open("scans/f66r.jpg")
boxes = {
    "l50_51_left": (60, 235, 1250, 440),
    "l50_51_right": (1150, 235, 2300, 440),
    "l63_left": (60, 1190, 1250, 1330),
    "l63_right": (1150, 1190, 2300, 1330),
}
for name, box in boxes.items():
    c = im.crop(box)
    c = c.resize((int(c.width * 1.4), int(c.height * 1.4)), Image.LANCZOS)
    c.save(f"{out}/leaf_{name}.jpg", quality=92)
    print(name, c.size)
