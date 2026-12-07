"""
Can the signs under the rays of the drawn wheel carry a language at all? A bound computed without any reader.

Question  under family C of spoj_common.py a word is the sign on the ray of its anchor on the ring its edit names,
          and a letter is a function of the sign. Is the entropy of those signs in a stretch at least the entropy
          of the letters of a language?
Measure   the entropy (bits per word) of the classes (place of the anchor, value of the edit's part): no table and
          no quarter can give the signs more; and the lowest and the highest entropy of the signs over the 24
          tables value -> ring and the 4 quarters. Beside, the entropy of the seventeen folded letters of the
          languages of box.plaintext.folded17 and the shares of their four most frequent letters.
Null      none: a bound, not a test.
Control   none.
Merged    what spoj_common says.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/ring_entropy.py > results/2026-12-07_anchor_over_words/ring_entropy_run.txt
"""

from __future__ import annotations

import numpy as np

import spoj_text
import spoj_common as spoj
from box import sources
from box.wheel import rays
from box.plaintext import folded17

LANGUAGES = ("latin", "italian", "occitan", "mhg")
STRETCHES = (("hand 2", 12), ("hand 3", 12), ("f57r+f66r", 2))


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    for language in LANGUAGES:
        model = folded17.trained(language, folded17.held_out_text(language))
        shares = np.exp2(model.uni)
        shares = np.sort(shares / shares.sum())[::-1]
        bits = float(-(shares * np.log2(shares)).sum())
        print(f"{language}: letters {bits:.3f} bits, top shares {' '.join(f'{share:.3f}' for share in shares[:4])}")

    signs, _ = spoj.sign_table()
    print(
        "\nstretch | axis | bits of the classes (place, value) | bits of the signs, lowest .. highest over 96 | top classes"
    )
    for unit, pages in STRETCHES:
        text = spoj_text.manuscript(unit, pages)
        for axis in spoj.axes_c():
            places = spoj.anchors_of(text, axis.rule)
            values = spoj.ring_values(text, axis.part)
            classes = places * len(rays.RINGS) + values
            found = [
                spoj.entropy(signs[quarter, places, np.array(table)[values]])
                for table in spoj.TABLES
                for quarter in range(rays.QUARTERS)
            ]
            top = np.sort(np.bincount(classes))[::-1][:3] / len(text)
            print(
                f"{text.name} | {axis} | {spoj.entropy(classes):.3f} | {min(found):.3f} .. {max(found):.3f} | "
                + " ".join(f"{share:.3f}" for share in top)
            )


if __name__ == "__main__":
    main()
