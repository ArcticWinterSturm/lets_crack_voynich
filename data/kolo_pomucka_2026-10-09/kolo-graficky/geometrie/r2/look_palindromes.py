"""
The three words of ring 1 that read the same from both ends (soeos, sos, yty) cut from the scan, unrolled
and enlarged, each beside its own mirror image.
"""
import sys
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "zobacky"))
import zob

FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
WORDS = {"soeos": (322.5, 9.5), "sos": (15.0, 6.6), "yty": (88.5, 7.0), "okees": (342.6, 8.6), "soefchees": (356.8, 12.6)}
cuts = []
for word, (start, span) in WORDS.items():
    cut = zob.band(1090, 1300, start, span, 90.0, 1.9)
    mirrored = Image.fromarray(numpy.fliplr(numpy.asarray(cut)))
    panel = Image.new("RGB", (cut.width * 2 + 30, cut.height + 34), "white")
    panel.paste(cut, (0, 34))
    panel.paste(mirrored, (cut.width + 30, 34))
    draw = ImageDraw.Draw(panel)
    draw.text((6, 4), f"{word}  (on the left as it stands, on the right mirrored)", fill="black", font=FONT)
    cuts.append(panel)
page = Image.new("RGB", (max(cut.width for cut in cuts), sum(cut.height for cut in cuts) + 10 * len(cuts)), "white")
at = 0
for cut in cuts:
    page.paste(cut, (0, at))
    at += cut.height + 10
page.save(HERE / "palindromes.jpg", quality=92)
print(page.size)
