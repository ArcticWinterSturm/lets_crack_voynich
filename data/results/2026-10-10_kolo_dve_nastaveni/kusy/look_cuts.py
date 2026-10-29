"""
Check of the cutter: every word of the leaf with its pieces, and the column pairs of the design blocks piece by piece.

Run: python3 look_cuts.py [all]
"""

from __future__ import annotations

import sys
import kusy_common as kc

FIELDS = ("start", "gallows", "group", "ending", "front", "e", "back", "residue")


def main() -> None:
    blocks = kc.transcript_blocks() + kc.project_blocks()
    show_all = "all" in sys.argv[1:]
    for block in blocks:
        if not block.design and not show_all:
            continue
        print(f"\nBLOCK {block.word} ({block.source}){' DESIGN' if block.design else ''}")
        for line in block.lines:
            print(f"  {line.locus} sign {line.sign}: {' '.join(line.cells)}")
            for cell in line.cells:
                c = kc.cut(cell)
                print(f"      {cell:<14} {c.word:<14} " + "  ".join(f"{name}={getattr(c, name)}" for name in FIELDS))
        for first, second in kc.line_pairs(block):
            print(f"  pairs {first.sign} -> {second.sign}")
            for name in FIELDS:
                print(f"      {name:<8} " + "  ".join(f"{kc.unit(a, name)}>{kc.unit(b, name)}" for a, b in kc.columns(first, second)))


if __name__ == "__main__":
    main()
