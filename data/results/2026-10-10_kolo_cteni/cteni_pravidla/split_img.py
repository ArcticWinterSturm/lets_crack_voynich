import sys
from PIL import Image

src, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src)
h = im.height // n
for i in range(n):
    im.crop((0, i * h, im.width, min(im.height, (i + 1) * h + 20))).save(f"{out}_{i}.jpg", quality=90)
print(im.size)
