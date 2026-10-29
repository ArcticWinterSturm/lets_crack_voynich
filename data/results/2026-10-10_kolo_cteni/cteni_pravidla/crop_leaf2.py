import sys
from PIL import Image

out = sys.argv[1]
im = Image.open("scans/f66r.jpg")
x0, x1 = 60, 2300
y0, y1 = 230, 470
n = 4
step = (x1 - x0) // n
for i in range(n):
    box = (x0 + i * step - 30, y0, x0 + (i + 1) * step + 30, y1)
    c = im.crop(box)
    c = c.resize((int(c.width * 2.4), int(c.height * 2.4)), Image.LANCZOS)
    c.save(f"{out}/leaf_top_{i}.jpg", quality=92)
    print(i, box, c.size)
