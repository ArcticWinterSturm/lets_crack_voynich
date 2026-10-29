"""
Writes pack.json: the wheel of f57v item by item and the leaf f66r line by line, for the crackers.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import json
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f66r_line_decoding as decoding
from lines import GLYPHS
from pathlib import Path

HERE = Path(__file__).parent
TRANSCRIPT = Path("../papir_prepis.txt")
COLUMNS = re.compile(r"\s{2,}")
QUARTER = 17


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    pack = {
        "row": row_of(wheel),
        "ring1": ring_of(wheel, "prstenec1"),
        "ring3": ring_of(wheel, "prstenec3"),
        "ring4": ring_of(wheel, "prstenec4"),
        "leaf_project": [{"column_word": block.word, "lines": [{"sign": line.sign, "locus": line.locus, "words": ["".join(glyphs) for glyphs in line.written]} for line in block.lines]} for block in decoding.blocks_of_leaf()],
        "leaf_remotefox": transcript(),
    }
    bounds = [pack["row"][quarter * QUARTER]["start"] for quarter in range(4)]
    edges = [(pack["row"][quarter * QUARTER - 1]["end"] + (bounds[quarter] - pack["row"][quarter * QUARTER - 1]["end"]) % 360 / 2) % 360 for quarter in range(4)]
    pack["row_quarter_starts"] = [round(edge, 1) for edge in edges]
    print("the quarters of the row start at", pack["row_quarter_starts"], "and are", [round((edges[(quarter + 1) % 4] - edges[quarter]) % 360, 1) for quarter in range(4)], "degrees wide")
    for name in ("ring1", "ring3", "ring4"):
        count = len(pack[name])
        for item in pack[name]:
            item["quarter_by_row_angle"] = max(range(4), key=lambda quarter: -((item["middle"] - edges[quarter]) % 360))
            item["quarter_by_count"] = item["index"] * 4 // count
            item["quarter_by_count_with_start_bar"] = (item["index"] + 1) * 4 // (count + 1)
        for field in ("quarter_by_row_angle", "quarter_by_count", "quarter_by_count_with_start_bar"):
            print(f"  {name} {field}: " + " | ".join(" ".join(item["text"] for item in pack[name] if item[field] == quarter) for quarter in range(4)))
            print("     items: " + " / ".join(str(sum(item[field] == quarter for item in pack[name])) for quarter in range(4)) + "; words: " + " / ".join(str(sum(item[field] == quarter and item["kind"] == "word" for item in pack[name])) for quarter in range(4)))
    (HERE / "pack.json").write_text(json.dumps(pack, ensure_ascii=False, indent=1))
    for name in ("row", "ring1", "ring3", "ring4"):
        print(name, len(pack[name]))
    for block in pack["leaf_remotefox"]:
        print(block["column_word"], [(line["sign"], len(line["columns"])) for line in block["lines"]])


def row_of(wheel: virtual.Wheel) -> list[dict]:
    row = sorted(wheel.standing(virtual.ROW), key=lambda sign: (sign.middle - along.DRAWN_START) % 360)
    return [{"index": at, "place": at % QUARTER, "quarter": at // QUARTER, "sign": sign.shown, "start": round(sign.start, 1), "middle": round(sign.middle, 1), "end": round(sign.end, 1)} for at, sign in enumerate(row)]


def ring_of(wheel: virtual.Wheel, name: str) -> list[dict]:
    items = wheel.standing(name)
    return [{"index": at, "text": item.shown, "kind": "word" if len(GLYPHS.findall(item.text)) >= 3 and not item.text[0].isdigit() else "mark", "start": round(item.start, 1), "middle": round(item.middle, 1), "end": round(item.end, 1)} for at, item in enumerate(items)]


def transcript() -> list[dict]:
    """
    The transcript of RemoteFox with his columns kept: a column may hold several words.
    """
    blocks: list[dict] = []
    for raw in TRANSCRIPT.read_text().splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue

        cells = [cell for cell in COLUMNS.split(raw.strip()) if cell]
        if not raw[0].isspace():
            blocks.append({"column_word": cells[0], "lines": []})
            cells = cells[1:]
        blocks[-1]["lines"].append({"sign": plain(cells[0]), "columns": [[plain(word) for word in re.split(r"[ ,]+", cell) if word] for cell in cells[1:]], "as_written": cells[1:]})
    return blocks


def plain(text: str) -> str:
    """
    One reading of a cell: the first of two readings, brackets and the paragraph sign taken off.
    """
    text = re.sub(r"\{((?:\([a-z]+\)|[^/{}()])+)/(?:\([a-z]+\)|[^{}()])*[})]", r"\1", text)
    return text.replace("(", "").replace(")", "").replace("|", "")


if __name__ == "__main__":
    main()
