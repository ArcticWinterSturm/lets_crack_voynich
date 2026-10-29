"""
Is the first quarter of ring 3 of the wheel of f57v the record of a rewrite rule with two examples?
(RemoteFox, hypothesis 4 of remotefox_analyza_kola.md)

There stand `o d okeeod` and `l o lkeeol`: two marks, then a word that starts with the first mark and ends with
both of them, around one middle (kee). Read as a rule: take a middle, the marks say how to dress it. Three
places to look:

Wheel   Every group of marks of rings 1 and 3 against the word after it and the word before it: the word
        starts with the first mark, ends with the last mark, ends with the last two marks in their order or
        reversed, and the whole frame (starts with the first and ends with both). Null: the same words dealt
        anew among the groups, TRIALS times. A frame planted in the wheel is counted by construction, so the
        count needs no control; what the null says is how rare two frames are.
Book    If the frame is a rule of the script, the paragraphs of the book should have more words that start
        with the glyph they end with (the first glyph is one of the last two) than chance gives. Counted in
        words of LONG glyphs and more. Null: the first glyphs dealt anew among the words with the same middle
        (the word without its first glyph and its last two), DEALS times; it keeps what a middle asks of its
        start. The two frames of the wheel, o...od and l...ol, are counted the same way, and the middles that
        wear both are listed. The spread of the null says how many planted frames the count would see.
        Whether the two frames share middles more than frames do: every pair of frames (a first glyph with
        a pair of last glyphs) that have FLOOR middles each and differ in both parts, by the share of the
        middles of the smaller one that the other wears too; once on the text as it stands in the form and
        once with the free variants merged (k and t are then one glyph, so oteeod is okeeod).
Loose   Two single glyphs standing loose before a word in a line of the book, the way the marks stand on the
        wheel: how often the word starts with the first and ends with both. Null: the words dealt anew among
        the pairs. Single glyphs of the transliteration often hang on the next word on the scans (I45), so
        this says little by itself.

The wheel is read as RemoteFox reads it (f57v_reading.py); a mark of two glyphs counts as two marks. The book
is taken in all six forms of the text (metrics.STACKS), paragraphs only; f57v has no paragraphs, so it does not
enter. Nothing is merged.

Prediction, written before the first run: on the wheel the whole frame fits only at the two known items and no
other group fits it; two frames come up in well under one dealing in a hundred. In the book words that start
with the glyph they end with are not more common than the null gives, o...od and l...ol share no middle or
nearly none, and loose pairs fit their word no more often than dealt words.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_rewrite_rule.py > f57v_rewrite_rule_run.txt
"""

from __future__ import annotations

import corpus
import random
import metrics
import statistics
import f57v_turntable as wheel
from typing import Callable
from f57v_reading import joined
from f57v_ring_order import glyphs
from f57v_ring_order import things
from collections import Counter
from collections import defaultdict
from theory_page_figures import code
from f57v_ring_order import mark_groups

Word = tuple[str, ...]
Fit = Callable[[Word, Word], bool]

RINGS = {"prstenec1": "1", "prstenec3": "3"}
TRIALS = 100_000
DEALS = 200
LONG = 4
FLOOR = 10
FRAMES = {"o…od": ("o", ("o", "d")), "l…ol": ("l", ("o", "l"))}
NAMES = {"written": "jak je psán", "clean": "očištěný", "careful": "opatrný řez", "loose": "volný řez", "standing": "samostatná slova", "bucket": "bucket"}


def main() -> None:
    groups = groups_of_wheel()
    print("### Skupiny značek a slova kolem nich\n")
    print("| prstenec | slovo před | značky | slovo za | slovo za začíná první značkou | končí oběma |")
    print("|---|---|---|---|---|---|")
    for ring, before, marks, after in groups:
        both = "v pořadí" if ends_in_order(marks, after) else "obráceně" if ends_reversed(marks, after) else "ne"
        print(f"| {ring} | {shown(before)} | {' '.join(code(mark) for mark in marks)} | {shown(after)} | {'ano' if starts(marks, after) else 'ne'} | {both if len(marks) > 1 else '–'} |")
    print()

    on_wheel(groups, "za", [after for _, _, _, after in groups])
    on_wheel(groups, "před", [before for _, before, _, _ in groups])
    in_book()
    twins()
    loose_pairs()


def groups_of_wheel() -> list[tuple[str, Word, Word, Word]]:
    """
    Every group of marks of rings 1 and 3 with the word before it and the word after it (around the ring),
    all three as glyphs; the marks of a group flattened into single glyphs.
    """
    items = joined(wheel.ring_items())
    found = []
    for name, ring in RINGS.items():
        row = things(name, items[name])
        marked = mark_groups(name, items[name])
        for place, thing in enumerate(row):
            if thing not in marked:
                continue

            marks = tuple(glyph for mark in thing[0].split() for glyph in glyphs(mark))
            found.append((ring, glyphs(row[place - 1][0]), marks, glyphs(row[(place + 1) % len(row)][0])))

    return found


def on_wheel(groups: list[tuple[str, Word, Word, Word]], side: str, words: list[Word]) -> None:
    fits: dict[str, tuple[Fit, int]] = {
        "slovo začíná první značkou": (starts, 1),
        "slovo končí poslední značkou": (ends, 1),
        "slovo končí oběma značkami v pořadí": (ends_in_order, 2),
        "slovo končí oběma značkami obráceně": (ends_reversed, 2),
        "celý rám: začíná první a končí oběma": (frame, 2),
    }
    print(f"### Značky proti slovu {side} nimi\n")
    print("| co | skupin | sedí | které | při novém rozdání slov v průměru | tolik nebo víc |")
    print("|---|---|---|---|---|---|")
    dealer = random.Random(0)
    dealt_words = list(words)
    dealt = {name: [] for name in fits}
    for _ in range(TRIALS):
        dealer.shuffle(dealt_words)
        for name, (fit, least) in fits.items():
            dealt[name].append(sum(1 for (_, _, marks, _), word in zip(groups, dealt_words) if len(marks) >= least and fit(marks, word)))

    for name, (fit, least) in fits.items():
        tried = [(marks, word) for (_, _, marks, _), word in zip(groups, words) if len(marks) >= least]
        found = [(marks, word) for marks, word in tried if fit(marks, word)]
        as_many = sum(1 for count in dealt[name] if count >= len(found))
        which = ", ".join(f"{' '.join(code(mark) for mark in marks)} {shown(word)}" for marks, word in found) or "–"
        print(f"| {name} | {len(tried)} | {len(found)} | {which} | {czech(statistics.mean(dealt[name]), 2)} | {czech(as_many / TRIALS * 100, 2)} % |")
    print()


def starts(marks: Word, word: Word) -> bool:
    return word[0] == marks[0]


def ends(marks: Word, word: Word) -> bool:
    return word[-1] == marks[-1]


def ends_in_order(marks: Word, word: Word) -> bool:
    return len(marks) > 1 and word[-2:] == marks[-2:]


def ends_reversed(marks: Word, word: Word) -> bool:
    return len(marks) > 1 and word[-2:] == marks[-2:][::-1]


def frame(marks: Word, word: Word) -> bool:
    return starts(marks, word) and (ends_in_order(marks, word) or ends_reversed(marks, word))


def in_book() -> None:
    print("### Slova knihy, která začínají znakem, kterým končí\n")
    print(f"Slova o {LONG} glyfech a víc v odstavcích. Nula: první glyfy rozdané znovu mezi slova se stejným středem, {DEALS}krát.\n")
    print("| podoba textu | slov | první glyf je jeden z posledních dvou | při novém rozdání | odchylek | " + " | ".join(f"{code(name)} / rozdání" for name in FRAMES) + " | středů, které nosí obojí |")
    print("|---|---|---|---|---|" + "---|" * (len(FRAMES) + 1))
    dealer = random.Random(0)
    shared_middles: dict[str, list[str]] = {}
    for stack, layers in metrics.STACKS.items():
        words = [word for paragraph in corpus.paragraphs(layers) for line in paragraph for word in line if len(word) >= LONG]
        by_middle: dict[Word, list[int]] = defaultdict(list)
        for place, word in enumerate(words):
            by_middle[word[1:-2]].append(place)

        firsts = [word[0] for word in words]
        seen = counted(firsts, words)
        dealt = []
        for _ in range(DEALS):
            for places in by_middle.values():
                drawn = [firsts[place] for place in places]
                dealer.shuffle(drawn)
                for place, first in zip(places, drawn):
                    firsts[place] = first
            dealt.append(counted(firsts, words))

        cells = []
        for number, name in enumerate(FRAMES, start=1):
            cells.append(f"{seen[number]} / {czech(statistics.mean(count[number] for count in dealt), 1)}")
        spread = statistics.pstdev(count[0] for count in dealt)
        mean = statistics.mean(count[0] for count in dealt)
        wearing = [{word[1:-2] for word in set(words) if word[0] == first and word[-2:] == last} for first, last in FRAMES.values()]
        common = sorted("".join(middle) for middle in wearing[0] & wearing[1])
        shared_middles[stack] = common
        print(f"| {NAMES[stack]} | {len(words)} | {seen[0]} ({czech(seen[0] / len(words) * 100, 1)} %) | {czech(mean, 0)} | {czech((seen[0] - mean) / spread, 1)} (jedna je {czech(spread, 0)} slov) | " + " | ".join(cells) + f" | {len(common)} z {len(wearing[0])} a {len(wearing[1])} |")
    print()
    for stack, common in shared_middles.items():
        print(f"- {NAMES[stack]}: {', '.join(code(middle) for middle in common) or 'žádný'}")
    print()


def twins() -> None:
    print("### Sdílejí rámy kola středy víc než jiné dvojice rámů?\n")
    print(f"Dvojice rámů, které mají aspoň {FLOOR} středů každý a liší se začátkem i koncem. Podíl je z menšího z obou rámů.\n")
    print("| podoba textu | volné tvary | středů `o…od` | středů `l…ol` | společných | podíl | dvojic rámů | se stejným nebo větším podílem |")
    print("|---|---|---|---|---|---|---|---|")
    listed = []
    for stack, layers in metrics.STACKS.items():
        for merged in (False, True):
            words = [word for paragraph in corpus.paragraphs(layers + ("merged",) * merged) for line in paragraph for word in line if len(word) >= LONG]
            middles: dict[tuple[str, Word], set[Word]] = defaultdict(set)
            for word in set(words):
                middles[(word[0], word[-2:])].add(word[1:-2])

            (outer, inner) = (middles[frame] for frame in FRAMES.values())
            seen = len(outer & inner) / min(len(outer), len(inner)) if outer and inner else 0.0
            wide = [frame for frame, found in middles.items() if len(found) >= FLOOR]
            shares = [len(middles[one] & middles[other]) / min(len(middles[one]), len(middles[other])) for place, one in enumerate(wide) for other in wide[place + 1 :] if one[0] != other[0] and one[1] != other[1]]
            as_much = sum(1 for share in shares if share >= seen)
            print(f"| {NAMES[stack]} | {'sloučené' if merged else 'jak jsou'} | {len(outer)} | {len(inner)} | {len(outer & inner)} | {czech(seen * 100, 0)} % | {len(shares)} | {czech(as_much / len(shares) * 100, 0)} % |")
            if stack == "written":
                counts = Counter("".join(word) for word in words)
                listed.append((merged, {name: sorted(((counts["".join(word)], "".join(word)) for word in set(words) if word[0] == first and word[-2:] == last), reverse=True) for name, (first, last) in FRAMES.items()}, sorted("".join(middle) for middle in outer & inner)))
    print()
    for merged, found, common in listed:
        print(f"Text, jak je psán, volné tvary {'sloučené' if merged else 'jak jsou'}:\n")
        for name, entries in found.items():
            print(f"- {code(name)}: " + ", ".join(f"{code(text)} {count}" for count, text in entries))
        print(f"- společné středy: {', '.join(code(middle) for middle in common) or 'žádný'}\n")


def counted(firsts: list[str], words: list[Word]) -> tuple[int, ...]:
    """
    How many words start with a glyph that is one of their last two, and how many wear each frame of the wheel,
    the first glyph of every word taken from `firsts`.
    """
    own = sum(1 for first, word in zip(firsts, words) if first in word[-2:])
    worn = [sum(1 for first, word in zip(firsts, words) if first == start and word[-2:] == last) for start, last in FRAMES.values()]
    return (own, *worn)


def loose_pairs() -> None:
    print("### Dva volné znaky před slovem v běžném textu\n")
    print("| podoba textu | dvojic se slovem za nimi | slovo začíná prvním znakem / rozdání | slovo končí oběma / rozdání | celý rám / rozdání | celý rám tolik nebo víc |")
    print("|---|---|---|---|---|---|")
    dealer = random.Random(0)
    for stack, layers in metrics.STACKS.items():
        found = []
        for paragraph in corpus.paragraphs(layers):
            for line in paragraph:
                for place in range(len(line) - 2):
                    if len(line[place]) == 1 and len(line[place + 1]) == 1 and len(line[place + 2]) > 1:
                        found.append((line[place] + line[place + 1], line[place + 2]))

        fits: tuple[Fit, ...] = (starts, lambda marks, word: ends_in_order(marks, word) or ends_reversed(marks, word), frame)
        seen = [sum(1 for marks, word in found if fit(marks, word)) for fit in fits]
        words = [word for _, word in found]
        dealt: list[list[int]] = [[] for _ in fits]
        for _ in range(TRIALS // 10):
            dealer.shuffle(words)
            for number, fit in enumerate(fits):
                dealt[number].append(sum(1 for (marks, _), word in zip(found, words) if fit(marks, word)))

        as_many = sum(1 for count in dealt[2] if count >= seen[2]) / len(dealt[2])
        print(f"| {NAMES[stack]} | {len(found)} | " + " | ".join(f"{count} / {czech(statistics.mean(counts), 1)}" for count, counts in zip(seen, dealt)) + f" | {czech(as_many * 100, 1)} % |")
    print()


def shown(word: Word) -> str:
    return code("".join(word))


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
