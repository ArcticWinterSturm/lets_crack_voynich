"""
Opponent O13: the three words of ring 1 that the seeker reads the same from both ends, cut upright.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import upright

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
pieces = [("soeos 323.5-330.75", 322.5, 331.75), ("sos 16.05-20.5", 15.0, 21.5), ("yty 89.55-94.35", 88.5, 95.4), ("okees 343.55-350.15", 342.5, 351.0), ("soefchees 357.75-8.4", 356.8, 9.4)]
cuts = [(label, upright.cut(start, end, 1050, 1170, zoom=5.0)) for label, start, end in pieces]
width = max(piece.width for _, piece in cuts)
height = sum(piece.height + 30 for _, piece in cuts)
sheet = Image.new("RGB", (width, height), (255, 255, 255))
pen = ImageDraw.Draw(sheet)
top = 0
for label, piece in cuts:
    pen.text((6, top + 6), label, fill=(0, 0, 160))
    sheet.paste(piece, (0, top + 26))
    top += piece.height + 30
sheet.save(OUT / "p13_palindromes.jpg", quality=92)
print(sheet.size)
