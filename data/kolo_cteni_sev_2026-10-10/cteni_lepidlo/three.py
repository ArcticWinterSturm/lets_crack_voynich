"""
The one text held three times, with the glue off: what is the same in every writing and what is not; and the
fourth, shorter writing on ring 1.

Writings  ring 3 from the bar; f66r.50; f86v5.7; and ring 1 from the marks [s] [y] (daiir otey dshdy dkals oty
          pchchy), which begins with the same two rests when aiin and aiir are taken as one sign.
Levels    written; rest (start off; the paragraph letter p off); plain (free forms merged); bare (a run of e as
          one e, d before a last y dropped); and the units head | run of e | tail (kinds.units).
Counted   In the whole book (every locus, every hand): the places where a rest of a + strokes + n or r is
          followed by a rest that is k or t + e + (d)y at the level bare ('aiin tey'), and at how many of them
          one of the next REACH words is a bench + d + y word with no e (shdy, chdy, shddy, kshdy, dshdy). Next
          to it the same share after every other word of the book, as the chance of finding one.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > three_run.txt
"""

from __future__ import annotations

import re
import glue
import label_pages
from rests import bare
from kinds import units

WRITINGS = {
    "ring 3": "daiin otey ofchey shes",
    "ring 1": "daiir otey dshdy dkals oty pchchy",
    "f66r.50": "daiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals",
    "f86v5.7": "daiin qoteedy opchey qopor otol kshdy qopcheey shdar fchcfhy",
}
AIIN = re.compile(r"^ai*[nr]$")
TEY = re.compile(r"^key$")
SHDY = re.compile(r"^k?chd+y$")
REACH = 4


def main() -> None:
    print("########## the writings side by side (paragraph letter p left out)")
    for name, written in WRITINGS.items():
        words = written.split()
        rests = [glue.start_and_rest(word)[1] for word in words]
        print(f"\n{name}")
        print("   written  " + "  ".join(f"{word:9}" for word in words))
        print("   start    " + "  ".join(f"{glue.start_and_rest(word)[0] or '-':9}" for word in words))
        print("   rest     " + "  ".join(f"{rest:9}" for rest in rests))
        print("   plain    " + "  ".join(f"{glue.dress_off(rest):9}" for rest in rests))
        print("   bare     " + "  ".join(f"{bare(glue.dress_off(rest)):9}" for rest in rests))
        print("   units    " + "  ".join("+".join(f"{head or '0'}|{len(run)}|{tail or '0'}" for head, run, tail in units(rest)) for rest in rests))

    print(f"\n########## 'aiin tey' in the book and a bench + d + y word among the next {REACH} words")
    found, with_shdy = 0, 0
    anywhere, anywhere_with = 0, 0
    for page in label_pages.read().values():
        for line in page.lines:
            words = ["".join(word) for word in line.words]
            forms = [bare(glue.dress_off(glue.start_and_rest(word)[1])) for word in words]
            plains = [glue.dress_off(glue.start_and_rest(word)[1]) for word in words]
            for place in range(len(words) - 1):
                ahead = plains[place + 2 : place + 2 + REACH]
                has = any(SHDY.match(form) for form in ahead)
                if len(ahead) == REACH:
                    anywhere += 1
                    anywhere_with += has
                if AIIN.match(plains[place]) and TEY.match(forms[place + 1]):
                    found += 1
                    with_shdy += has
                    print(f"   {line.locus:10} {line.kind:3} hand {page.hand}: {' '.join(words[place : place + 2 + REACH])}{'   <- bench + d + y' if has else ''}")
    print(f"\n   places with 'aiin tey': {found}; with a bench + d + y word among the next {REACH}: {with_shdy}")
    print(f"   every place of the book with {REACH} words ahead: {anywhere}; with such a word among them: {anywhere_with} ({anywhere_with / anywhere:.1%})")
    print("   the wheel itself is in this list twice (ring 3 from the bar and ring 1 after [s][y]) when the transcription keeps the marks as words of their own; the marks stand between the words there")


if __name__ == "__main__":
    main()
