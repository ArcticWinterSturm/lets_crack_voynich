"""
Second look at every angle the report prvni_radek names: the items of the rings with their angles (pack),
the two turns of the inner disc (155.8 and 224.8 degrees), the rays of the tall signs of the row, the
spokes and the heads of the figures against the places of the row.
"""

from __future__ import annotations

from base import pack
from base import glyphs

SPOKES = {"aralarar": 57.2, "okeely": 134.6, "ocfhor okear": 225.5, "arkaldy": 327.2}
HEADS = (12, 93, 182, 270)
ALONG = (("otodaram", 43, 72), ("oparairdly", 124, 156), ("olkeedal", 196, 226), ("otardaly", 255, 306))


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def covers(item: dict, angle: float, turn: float = 0.0) -> bool:
    return (angle - item["start"] - turn) % 360 <= (item["end"] - item["start"]) % 360


def glyph_at(item: dict, place: int, turn: float = 0.0) -> tuple[float, float]:
    found = glyphs(item["text"])
    width = (item["end"] - item["start"]) % 360
    return (item["start"] + turn + width * place / len(found)) % 360, (item["start"] + turn + width * (place + 1) / len(found)) % 360


def main() -> None:
    data = pack()
    row = data["row"]
    for name in ("ring1", "ring3", "ring4"):
        print(name + ":", "  ".join(f"{i['index']}:{i['text']}[{i['start']:.1f}-{i['end']:.1f}]" for i in data[name]))
    print("row:", "  ".join(f"{r['quarter'] + 1}.{r['place'] + 1}:{r['sign']}[{r['start']:.1f}|{r['middle']:.1f}|{r['end']:.1f}]" for r in row))
    print()
    one = {i["text"]: i for i in data["ring1"]}
    three = {i["text"]: i for i in data["ring3"]}
    otey1 = next(i for i in data["ring1"] if i["text"] == "otey")
    otey3 = next(i for i in data["ring3"] if i["text"] == "otey")
    turn = (otey1["middle"] - otey3["middle"]) % 360
    print(f"turn that puts otey of ring 3 ({otey3['middle']}) under otey of ring 1 ({otey1['middle']}): {turn:.1f}")
    for bar in (301.0, 303.0, 304.0, 304.3, 305.0):
        at = (bar + turn) % 360
        over = [i["text"] + f"[{i['start']:.1f}-{i['end']:.1f}]" for i in data["ring1"] if covers(i, at)]
        near = sorted(data["ring1"], key=lambda i: apart(i["middle"], at))[:3]
        print(f"  bar of ring 3 taken at {bar}: stands at {at:.1f}; ring 1 item covering it: {over or 'none'}; nearest ring-1 items: {[(i['text'], i['middle']) for i in near]}; row signs nearest: {[(r['sign'], r['middle']) for r in sorted(row, key=lambda r: apart(r['middle'], at))[:2]]}")
    daiin3 = data["ring3"][0]
    print(f"  first item of ring 3 daiin [{daiin3['start']}-{daiin3['end']}] turned: [{(daiin3['start'] + turn) % 360:.1f}-{(daiin3['end'] + turn) % 360:.1f}]; last item of ring 3 {data['ring3'][-1]['text']} [{data['ring3'][-1]['start']}-{data['ring3'][-1]['end']}] turned: [{(data['ring3'][-1]['start'] + turn) % 360:.1f}-{(data['ring3'][-1]['end'] + turn) % 360:.1f}]")
    print("  whole turned ring 3 against ring 1 (item of ring 3, turned middle, ring-1 items whose span it overlaps):")
    for item in data["ring3"]:
        start, end = (item["start"] + turn) % 360, (item["end"] + turn) % 360
        over = [i["text"] for i in data["ring1"] if covers(i, start) or covers(i, end) or covers({"start": start, "end": end}, i["middle"])]
        print(f"    {item['text']:9} {start:6.1f}-{end:6.1f}  over it in ring 1: {' '.join(over) or '.'}")
    print()
    p3 = next(r for r in row if r["quarter"] == 2 and r["place"] == 8)
    turn2 = (p3["middle"] - daiin3["middle"]) % 360
    print(f"turn that puts daiin of ring 3 ({daiin3['middle']}) under p of quarter 3 ({p3['middle']}): {turn2:.1f}")
    ys = [i for i in data["ring4"] if i["text"] == "y"]
    os_ = [i for i in data["ring4"] if i["text"] == "o"]
    for item in (ys[0], os_[0], os_[1] if len(os_) > 1 else os_[0]):
        at = (item["middle"] + turn2) % 360
        near = sorted(row, key=lambda r: apart(r["middle"], at))[:2]
        print(f"  ring 4 {item['text']} (index {item['index']}, {item['middle']}) stands at {at:.1f}; nearest row signs {[(r['sign'], r['quarter'] + 1, r['middle'], round(apart(r['middle'], at), 1)) for r in near]}")
    print()
    print("tall signs of ring 4 words and the lone t, against the row (estimated place of the glyph):")
    for item in data["ring4"]:
        found = glyphs(item["text"]) if not item["text"].isdigit() else ()
        for place, glyph in enumerate(found):
            if glyph in "ktpf":
                start, end = glyph_at(item, place)
                mid = (start + ((end - start) % 360) / 2) % 360
                over = [f"{r['sign']}(q{r['quarter'] + 1}, {r['start']}-{r['end']})" for r in row if apart(r["middle"], mid) < 3.0]
                print(f"  {item['text']:8} {glyph} at {start:.1f}-{end:.1f} (middle {mid:.1f}); row signs within 3 degrees: {over}")
    print()
    print("what stands under place 9 of the row (its ink span) in rings 1, 3, 4:")
    for r in row:
        if r["place"] == 8:
            for name in ("ring1", "ring3", "ring4"):
                under = [f"{i['text']}[{i['start']:.1f}-{i['end']:.1f}]" for i in data[name] if covers(i, r["middle"])]
                near = sorted(data[name], key=lambda i: apart(i["middle"], r["middle"]))[:2]
                print(f"  quarter {r['quarter'] + 1} {r['sign']} at {r['middle']}: {name}: {under or 'gap'}; nearest {[(i['text'], i['start'], i['end']) for i in near]}")
    print()
    print("what stands on the ray of t of the row in each quarter:")
    for r in row:
        if r["place"] == 10:
            for name in ("ring1", "ring3", "ring4"):
                under = [f"{i['text']}[{i['start']:.1f}-{i['end']:.1f}]" for i in data[name] if covers(i, r["middle"])]
                print(f"  quarter {r['quarter'] + 1} t at {r['middle']}: {name}: {under or 'gap'}")
    print()
    print("spokes of the centre against the row:")
    for text, heading in SPOKES.items():
        near = sorted(row, key=lambda r: apart(r["middle"], heading))[:2]
        print(f"  {text} heads to {heading}: nearest row signs {[(r['sign'], 'quarter', r['quarter'] + 1, 'place', r['place'] + 1, r['middle']) for r in near]}")
    print("heads of the figures against t of the row and against place 9:")
    for head in HEADS:
        t = min((r for r in row if r["place"] == 10), key=lambda r: apart(r["middle"], head))
        nine = min((r for r in row if r["place"] == 8), key=lambda r: apart(r["middle"], head))
        near = min(row, key=lambda r: apart(r["middle"], head))
        print(f"  head at {head}: nearest t at {t['middle']} ({apart(t['middle'], head):.1f} away); nearest place 9 at {nine['middle']} ({apart(nine['middle'], head):.1f} away); nearest row sign {near['sign']} place {near['place'] + 1} at {near['middle']}")
    widths = [apart(row[i + 1]["middle"], row[i]["middle"]) for i in range(len(row) - 1)]
    print(f"  a place of the row is on average {sum(widths) / len(widths):.1f} degrees wide")
    print()
    print("arcs of the centre: estimated place of the tall sign")
    for text, start, end in ALONG:
        found = glyphs(text)
        for place, glyph in enumerate(found):
            if glyph in "ktpf":
                mid = start + (end - start) * (place + 0.5) / len(found)
                print(f"  {text} [{start}-{end}]: {glyph} is glyph {place + 1} of {len(found)}, at about {mid:.1f}; row quarter starts {data['row_quarter_starts']}")


if __name__ == "__main__":
    main()
