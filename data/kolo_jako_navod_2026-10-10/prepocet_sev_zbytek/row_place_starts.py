"""
Is the end of the sign 172 a special place for the words of ring 1? For every place of the row (1 to 17) and
every copy: how many degrees after the end of that sign the next word of ring 1 (and of ring 3) starts, and
which word it is. The claim of hypothesis 2 is the last row: rkedam, dkals, qokar after the three inner 172.
"""

from __future__ import annotations

import lib


def main() -> None:
    rings = lib.wheel()
    row = rings["prstenec2"]
    for name in ("prstenec1", "prstenec3"):
        words = [item for item in rings[name] if not item.mark]
        print(f"{name[-1]}. ring: degrees from the end of the sign to the start of the next word, copies 1 to 4; the largest of the three inner copies (2, 3, 4)")
        ranked = []
        for place in range(17):
            found = []
            for copy in range(4):
                sign = row[copy * 17 + place]
                word = min(words, key=lambda item: (item.start - sign.end) % 360)
                found.append(((word.start - sign.end) % 360, word.text))
            # the sign 172 of copy k ends where copy k + 1 begins: its inner cuts are those of copies 1, 2, 3
            inner = found[:3] if place == 16 else found[1:]
            ranked.append((max(gap for gap, _ in inner), place, row[place].text, found))
        for worst, place, sign, found in sorted(ranked):
            print(f"   place {place + 1:2} {sign:5} largest {worst:5.1f}   " + "  ".join(f"{gap:5.1f} {text}" for gap, text in found))


if __name__ == "__main__":
    main()
