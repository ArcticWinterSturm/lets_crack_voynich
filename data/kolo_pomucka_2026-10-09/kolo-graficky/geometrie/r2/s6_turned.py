"""
Play S6: the price of "every break between paragraphs of f66r falls into a gap between items of ring 3".
Each ring is turned by every half degree (720 positions) and the breaks that hold a gap of the ring are
counted (a break is the span between the threads of the two signs next to it). Printed: how many of the
five breaks hold a gap as the wheel is drawn, and how many of the 720 positions give five, four, ...
Also the same with the thread led to the word column (x = 180) and to the start of the text (x = 370).
"""
import sheet

made = sheet.wheel()
BREAKS = [(7, 8), (13, 14), (17, 18), (18, 19), (21, 22)]


def gaps(ring: str) -> list[tuple[float, float]]:
    items = made.standing(ring)
    out = []
    for one, other in zip(items, items[1:] + items[:1]):
        width = (other.start - one.end) % 360
        if 0 < width < 180:
            out.append((one.end % 360, width))
    return out


def held(spans: list[tuple[float, float]], found: list[tuple[float, float]], turn: float) -> int:
    count = 0
    for low, high in spans:
        for start, width in found:
            begin = (start + turn - low) % 360
            if begin > 180:
                begin -= 360
            if begin <= high - low and begin + width >= 0:
                count += 1
                break
    return count


for label, column in (("thread to the sign of the line", None), ("thread to the word column (x=180)", 180), ("thread to the start of the text (x=370)", 370)):
    angles = [sheet.thread(x if column is None else column, y) for _, x, y in sheet.SIGNS]
    spans = [(angles[before - 1], angles[after - 1]) for before, after in BREAKS]
    print(label, " breaks:", ", ".join(f"{low:.1f}-{high:.1f}" for low, high in spans))
    for ring in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
        found = gaps(ring)
        drawn = held(spans, found, 0.0)
        counts = [held(spans, found, step / 2) for step in range(720)]
        said = "  ".join(f"{value} breaks: {counts.count(value)}" for value in range(5, -1, -1))
        print(f"   ring {sheet.SHORT[ring]} as drawn {drawn} of 5; of 720 turns  {said}")
