"""
Do the three writings of the opening share ONLY the rest? What the table calls free (start and dress), slot by slot.

Slots     word 1 (rest N): start, form of the sign N
          word 2 (rest key): start, k or t, number of e, edy or ey
          word 3 (rest pchey): start, p or f, bench ch or sh, number of e, edy or ey
          Eleven slots. Counted: slots in which all three writings carry the same value, and slots in which the
          two pages (f66r.50, f86v5.7) carry the same value.
Model     What the proposal says a writing is: the rest is given and start and dress are put on freely. Every
          writing draws a written word of the book among the places of the same loose rest, DRAWS times.
          'book'   every writing draws from the whole book
          'hands'  the wheel draws from hand 1, the two pages from hands 2, 3 and 5 together (hand 5 alone
                   writes the third rest once); the three words themselves are taken out of what is drawn from
          Printed: the mean number of agreeing slots and the share of draws with at least the real number.
Merged    Nothing; the slots are read on the word as written, place letter off.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t7_dress_run.txt
"""

from __future__ import annotations

import random

import strip
import word_parts

DRAWS = 20000
SEED = 20261105
WRITINGS = ("f57v.R3", "f66r.50", "f86v5.7")
SLOTS = (("start", "n"), ("start", "kt", "e", "d"), ("start", "pf", "bench", "e", "d"))


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    by_name = {line.where: line for line in lines}
    openings = [[word.text for word in by_name[name].words if word is not None][:3] for name in WRITINGS]

    print("########## the three writings, slot by slot")
    agree_three = agree_pages = slots = 0
    for place in range(3):
        for slot in SLOTS[place]:
            values = [anatomy(words[place])[slot] for words in openings]
            slots += 1
            agree_three += len(set(values)) == 1
            agree_pages += values[1] == values[2]
            print(f"   word {place + 1} {slot:6} wheel {values[0]:5} f66r.50 {values[1]:5} f86v5.7 {values[2]:5} all three the same: {'yes' if len(set(values)) == 1 else 'no':3}  the two pages the same: {'yes' if values[1] == values[2] else 'no'}")
    print(f"   {slots} slots: all three the same in {agree_three}, the two pages the same in {agree_pages}")

    loose = {text: strip.rest(text, "loose") for text in {word.text for line in lines for word in line.words if word is not None and not word.mark}}
    for model in ("book", "hands"):
        pools = []
        for place in range(3):
            rest = loose[openings[0][place]]
            per_writing = []
            for at, name in enumerate(WRITINGS):
                wanted = "12345-" if model == "book" else "1" if at == 0 else "235"
                pool = [word.text for line in lines if line.hand in wanted for word in line.words if word is not None and not word.mark and loose[word.text] == rest]
                if model == "hands":
                    pool.remove(openings[at][place])
                per_writing.append(pool)
            pools.append(per_writing)
        three, pages = [], []
        for _ in range(DRAWS):
            count_three = count_pages = 0
            for place in range(3):
                drawn = [anatomy(rng.choice(pool)) for pool in pools[place]]
                for slot in SLOTS[place]:
                    values = [found[slot] for found in drawn]
                    count_three += len(set(values)) == 1
                    count_pages += values[1] == values[2]
            three.append(count_three)
            pages.append(count_pages)
        sizes = ", ".join("/".join(str(len(pool)) for pool in per_writing) for per_writing in pools)
        print(f"\n########## model '{model}' ({DRAWS} draws; places drawn from, per word wheel/f66r.50/f86v5.7: {sizes})")
        print(f"   slots all three the same: real {agree_three} | drawn {sum(three) / DRAWS:5.2f} on average, at least {agree_three} in {sum(value >= agree_three for value in three) / DRAWS:6.1%} of the draws")
        print(f"   slots the two pages the same: real {agree_pages} | drawn {sum(pages) / DRAWS:5.2f} on average, at least {agree_pages} in {sum(value >= agree_pages for value in pages) / DRAWS:6.1%} of the draws")


def anatomy(word: str) -> dict[str, str]:
    signs = strip.glyphs(word)
    start, core, ending = word_parts.split(signs)
    rest = core + ending
    runs, run = [], 0
    for sign in rest + ("",):
        if sign == "e":
            run += 1
        elif run:
            runs.append(str(run))
            run = 0
    forms, at = [], 0
    while at < len(rest):
        if rest[at] == "a" and at + 2 < len(rest) and set(rest[at + 1]) == {"i"} and rest[at + 2] in ("n", "r"):
            forms.append("".join(rest[at : at + 3]))
            at += 3
        elif rest[at] == "a" and rest[at + 1 : at + 2] == ("r",):
            forms.append("ar")
            at += 2
        else:
            at += 1
    return {
        "start": "".join(start) or "-",
        "n": ".".join(forms) or "-",
        "kt": ".".join(sign for sign in rest if sign in ("k", "t", "ckh", "cth")) or "-",
        "pf": ".".join(sign for sign in rest if sign in ("p", "f", "cph", "cfh")) or "-",
        "bench": ".".join(sign for sign in rest if sign in ("ch", "sh")) or "-",
        "e": ".".join(runs) or "-",
        "d": "dy" if len(rest) >= 3 and rest[-2:] == ("d", "y") else "y" if rest[-1:] == ("y",) else "-",
    }


if __name__ == "__main__":
    main()
