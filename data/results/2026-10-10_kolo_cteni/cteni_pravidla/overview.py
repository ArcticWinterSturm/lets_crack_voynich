import sys
from PIL import Image

out = sys.argv[1]
for name in ("f57v", "f66r"):
    im = Image.open(f"scans/{name}.jpg")
    w, h = im.size
    im.resize((w // 3, h // 3), Image.LANCZOS).save(f"{out}/{name}_small.jpg", quality=85)
    print(name, im.size)
