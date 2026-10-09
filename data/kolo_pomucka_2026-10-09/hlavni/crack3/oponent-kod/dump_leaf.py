"""
Dump of the column of f66r as the shared reader gives it: word, sign, line, paragraph.
"""

from __future__ import annotations

import f66r_figure as leaf
import f66r_line_decoding as decoding


def main() -> None:
    ends = leaf.paragraph_ends()
    print("paragraph ends:", sorted(ends, key=lambda locus: int(locus.split(".")[1])))
    paragraph = 1
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            first = " ".join("".join(word) for word in line.written[:4])
            print(f"{block.word:<8} {line.sign:<5} {line.locus or '(no line)':<10} par {paragraph}  {first}")
            paragraph += line.locus in ends


if __name__ == "__main__":
    main()
