"""
Helpers for the play with the beaks and marks of the wheel of f57v: the wheel to turn, the scan unrolled
into a straight strip with every ring turned by itself (so that a turned wheel can be looked at), and a
few strokes over it.

Nothing is measured here. Imported by the play scripts of this folder.
"""
from __future__ import annotations
import math
import numpy
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from scipy import ndimage

HERE = Path(__file__).parent
SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
BANDS = {"stred": (0, 505), "prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340), "vne": (1340, 1480)}
ORDER = ("vne", "prstenec1", "prstenec2", "prstenec3", "prstenec4")
ROW, OUTER, THIRD, INNER = "prstenec2", "prstenec1", "prstenec3", "prstenec4"
RINGS = (OUTER, ROW, THIRD, INNER)
PLACE = 360 / 68
BEAKS = ("v", "vs", "vo", "169v")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_pixels = None


def build() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def pixels() -> numpy.ndarray:
    global _pixels
    if _pixels is None:
        _pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    return _pixels


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size)


def band(inner: float, outer: float, start: float, span: float, per_degree: float, zoom: float, turned: float = 0.0) -> Image.Image:
    """
    A band of the scan between two radii unrolled: the angle runs to the right from start over span
    degrees, per_degree points of the picture to a degree (the same for every band, so that what stands on
    one ray stands one over the other), the outer edge is up. turned is the turn of the ring (clockwise):
    the band shows what stands at those angles after the turn.
    """
    width = max(8, int(span * per_degree))
    height = max(4, int((outer - inner) * zoom))
    angles = numpy.radians(start - turned + numpy.linspace(0, span, width))
    radii = numpy.linspace(outer, inner, height)
    x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    channels = [ndimage.map_coordinates(pixels()[:, :, channel], [y, x], order=1, mode="constant", cval=255) for channel in range(3)]
    return Image.fromarray(numpy.stack(channels, axis=-1).astype(numpy.uint8))


class Sheet:
    """
    The rings unrolled one under the other for a span of angles, each turned as the wheel is; strokes are
    given in degrees and rings.
    """

    def __init__(self, wheel: virtual.Wheel, start: float, span: float, per_degree: float = 20.0, zoom: float = 1.0, rings: tuple[str, ...] = ORDER, labels: bool = True, top: int = 30) -> None:
        self.wheel, self.start, self.span, self.per_degree, self.zoom, self.rings = wheel, start % 360, span, per_degree, zoom, rings
        self.tops, at = {}, top
        strips = []
        for name in rings:
            inner, outer = BANDS[name]
            turned = wheel.turned.get(name, 0.0) if name != "vne" else wheel.turned.get(OUTER, 0.0)
            cut = band(inner, outer, self.start, span, per_degree, zoom, turned)
            strips.append((at, cut))
            self.tops[name] = (at, at + cut.height)
            at += cut.height
        self.image = Image.new("RGB", (int(span * per_degree), at + 4), "white")
        for top_of, cut in strips:
            self.image.paste(cut, (0, top_of))
        self.draw = ImageDraw.Draw(self.image)
        for name in rings:
            self.draw.line([(0, self.tops[name][0]), (self.image.width, self.tops[name][0])], fill=(150, 150, 150), width=1)
        if labels:
            self.label()
        self.scale()

    def x(self, angle: float) -> float:
        return ((angle - self.start) % 360) * self.per_degree

    def y(self, name: str, part: float = 0.5) -> float:
        top, bottom = self.tops[name]
        return top + (bottom - top) * part

    def scale(self) -> None:
        first = int(math.ceil(self.start / 5) * 5)
        for step in range(0, int(self.span) + 1, 5):
            angle = (first + step) % 360
            if (angle - self.start) % 360 > self.span:
                continue
            self.draw.line([(self.x(angle), 22), (self.x(angle), 30)], fill="black", width=1)
            self.draw.text((self.x(angle) + 2, 6), f"{angle}", fill=(90, 90, 90), font=font(13))

    def label(self) -> None:
        for name in self.rings:
            if name == "vne":
                continue
            for item in self.wheel.standing(name):
                if (item.middle - self.start) % 360 > self.span:
                    continue
                colour = (176, 0, 0) if len(item.text) <= 2 and not item.text.isdigit() else (10, 47, 156)
                if item.text[:3] in ("169", "170", "171", "172"):
                    colour = (123, 31, 162)
                self.draw.text((self.x(item.middle), self.tops[name][0] + 3), item.shown, fill=colour, font=font(15), anchor="ma", stroke_width=2, stroke_fill="white")

    def ray(self, angle: float, colour=(220, 0, 0), width: int = 2, rings: tuple[str, ...] | None = None) -> None:
        names = rings or self.rings
        top = min(self.tops[name][0] for name in names)
        bottom = max(self.tops[name][1] for name in names)
        self.draw.line([(self.x(angle), top), (self.x(angle), bottom)], fill=colour, width=width)

    def box(self, name: str, start: float, end: float, colour=(220, 0, 0), width: int = 3) -> None:
        top, bottom = self.tops[name]
        left = self.x(start)
        if left > self.image.width:
            left -= 360 * self.per_degree
        right = left + ((end - start) % 360) * self.per_degree
        self.draw.rectangle([left - 3, top + 22, right + 3, bottom - 3], outline=colour, width=width)

    def note(self, name: str, angle: float, text: str, colour=(0, 0, 0), size: int = 16, part: float = 0.92) -> None:
        self.draw.text((self.x(angle), self.y(name, part)), text, fill=colour, font=font(size), anchor="mm", stroke_width=3, stroke_fill="white")

    def save(self, name: str, title: str = "") -> Path:
        path = HERE / name
        image = self.image
        if title:
            lines = title.split("\n")
            head = Image.new("RGB", (image.width, 24 * len(lines) + 8), "white")
            draw = ImageDraw.Draw(head)
            for number, line in enumerate(lines):
                draw.text((6, 4 + 24 * number), line, fill="black", font=font(17))
            whole = Image.new("RGB", (image.width, image.height + head.height), "white")
            whole.paste(head, (0, 0))
            whole.paste(image, (0, head.height))
            image = whole
        image.save(path, quality=90)
        print(f"{path}: {image.width} x {image.height}")
        return path


def stacked(sheets: list[Image.Image], path: Path, gap: int = 14) -> None:
    width = max(sheet.width for sheet in sheets)
    height = sum(sheet.height for sheet in sheets) + gap * (len(sheets) + 1)
    page = Image.new("RGB", (width + 2 * gap, height), "white")
    at = gap
    for sheet in sheets:
        page.paste(sheet, (gap, at))
        at += sheet.height + gap
    page.save(path, quality=90)
    print(f"{path}: {page.width} x {page.height}")


def at(wheel: virtual.Wheel, name: str, angle: float, reach: float = 3.0) -> str:
    """
    What a ring has on a ray: the item that covers it, else the nearest within reach, else the gap with its
    two neighbours.
    """
    items = wheel.standing(name)
    covering = [item for item in items if item.covers(angle)]
    if covering:
        return covering[0].shown
    near = min(items, key=lambda item: virtual.apart(item.middle, angle))
    if virtual.apart(near.middle, angle) <= reach:
        return near.shown
    after = min(range(len(items)), key=lambda place: (items[place].start - angle) % 360)
    return f"({items[after - 1].shown}|{items[after].shown})"


def beaks(wheel: virtual.Wheel) -> list[tuple[str, int, virtual.Standing]]:
    return [(name, place, item) for name in RINGS for place, item in enumerate(wheel.standing(name)) if item.text in BEAKS]


def beak_angle(item: virtual.Standing) -> float:
    """
    The angle of the v itself in an item: in 169v it is the right end, in vs and vo the left.
    """
    span = (item.end - item.start) % 360
    if item.text == "169v":
        return (item.start + span * 0.82) % 360
    if item.text in ("vs", "vo"):
        return (item.start + span * 0.25) % 360
    return item.middle
