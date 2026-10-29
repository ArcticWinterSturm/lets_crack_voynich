import sys
from PIL import Image

for path in sys.argv[1:]:
    im = Image.open(path)
    n = max(1, round(im.width / 1700))
    step = im.width // n
    for i in range(n):
        im.crop((i * step, 0, min(im.width, (i + 1) * step + 10), im.height)).save(path.replace(".jpg", f"_{i}.jpg"), quality=92)
    print(path.split("/")[-1], im.size, n)
