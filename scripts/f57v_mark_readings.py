"""
How is a group of marks on rings 1 and 3 of f57v to be read: thirteen readings, each looked up in the text.

RemoteFox, 10 Oct 2026. The wheel is the cipher device; rings 1 and 3 carry groups of marks and a word after
each. The seam table of the text (last glyph of a word -> start of the next one) is given. Which reading of a
group makes the wheel say what the table says? His questions: does the group belong to the word before it, is
the pair the other way round, is the pair a list of signs with which nothing is done?

Readings  A  the last mark is the end of the word before; the word after has the start the text gives most
             often after that end and before the first glyph of the rest of the word
          B  the same with the first mark
          C  the marks are nothing: the end of the word BEFORE the group decides the start of the word after
          D  the pair itself is a seam, first mark the end of a word, second the first glyph of the next
          E  the same the other way round
          F, G  the pair stands together inside words, in its order and the other way round
          H  the word before ends, the first mark begins what follows
          I  the last mark ends, the first glyph of the word after begins
          J, K  the marks are the frame of the word after (begins with the first, ends with the last), of the
             word before
          L  first and last mark are a common frame of words in the text
          M  after the last mark the next word gets no start
Counted   A to C: the start of the word on the wheel is the commonest start in the text in that place (ANO), with
          its share; places with fewer than FLOOR pairs in the text are left out. D to I, L, M: how many times
          more often than by the shares of both the pair stands so in the text; ANO from OFTEN times with at
          least FLOOR cases, ne up to SELDOM, in between left out. J, K: read off the wheel.
Beside    Reading A for every word of rings 1, 3 and 4, not only for the word after a group: the end of the
          item before it (a mark or a word), of the item two before it, and for comparison of the item after
          it (the ring read against the clock). And for the leaf f66r: the sign before a line as the end, the
          first word of the line as the word.
Reverse   From the text to the wheel: every rule of the text "after this end, before this first glyph of the
          rest, this start" with at least RULE_PAIRS pairs and a start in at least RULE_SHARE of them, and
          every place of rings 1, 3 and 4 where a word stands in that place: does it carry the start of the
          rule? Rules with no place on the wheel are listed too.
Not done  No dealing anew and nothing planted: this is a look at which reading fits, with eighteen groups, not
          a test.
Text      Bucket form, hands 1, 2 and 3 together, and hand 1 (it wrote the wheel). Free variants merged (t as
          k, f as p, sh as ch), on the wheel too. The rings as we read them (remotefox_analyza_kola.md); a
          group in brackets, the word before it and the word after it are its neighbours on the ring.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_mark_readings.py > f57v_mark_readings_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import word_parts
from collections import Counter

RING1 = "v saly soeos [vs ar] okees [o d] soefchees [l m] sos okey defo [f o] rkedam [sh] ofol sar ddal yty [s y] daiir otey dshdy dkals oty pchchy [a r] opaiin dal karody [v r] okeey daram qokar okal okal [d o l] shkeal dydas [o k] sher saiin"
RING4 = "[v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] ar [o] [r] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l] [o]"
F66R = "y pdaiin|o sair|s ykshedy|sh shdy|y qokeeody|d ykeeody|o dsheol|f tocpheey|169 dsholdaiir|x qocheky|air shor|d qokchey|sh ol|y pchof|f dalcheeeky|f dor|y shor|d psheody|s sair|f tosheo|c todeeey|172 saiir|x sshedy|o ysheeod|195 ydaiin|l tcheo|r daiin|t qokey|o dor|x sheol|p daiin|d lchey"
RULE_PAIRS, RULE_SHARE = 100, 0.55
RING3 = "daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro"
OFTEN, SELDOM, FLOOR = 1.5, 0.67, 5


def main() -> None:
    examples = [example for ring, written in (("1", RING1), ("3", RING3)) for example in groups(ring, written)]
    for hands in ("123", "1"):
        text = corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands=hands)
        words = [word for paragraph in text for line in paragraph for word in line if len(word) > 1]
        seams = [(a, b) for paragraph in text for line in paragraph for a, b in zip(line, line[1:]) if len(a) > 1 and len(b) > 1]
        across = Lifts((a[-1], b[0]) for a, b in seams)
        inside = Lifts((a, b) for word in words for a, b in zip(word, word[1:]))
        starts = {}
        for a, b in seams:
            start, first = shape(b)
            starts.setdefault((a[-1], first), Counter())[start] += 1
        bare_after = Lifts((a[-1], shape(b)[0]) for a, b in seams)
        frame = Lifts((word[0], word[-1]) for word in words)

        print(f"\n########## hands {hands}")
        print("\n  reading A, every group: the start of the word on the wheel and the commonest starts in the text in that place")
        for example in examples:
            last = glyph(example.marks[-1])
            start, first = shape(glyphs(example.after))
            found = starts.get((last, first), Counter())
            total = sum(found.values())
            top = ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(3)) if total else "-"
            print(f"     ring {example.ring}  [{' '.join(example.marks):6}] {example.after:10} after -{last:4} before {first:3}: wheel {start:3} | text ({total:4} pairs): {top}")
        readings = {
            "A  last mark = end of the word before; the word after has the start the text gives": lambda e: top_start(starts, glyph(e.marks[-1]), e.after),
            "B  first mark = end of the word before; the word after has that start": lambda e: top_start(starts, glyph(e.marks[0]), e.after) if len(e.marks) > 1 else None,
            "C  marks are nothing: the end of the word BEFORE the group decides the start of the word after": lambda e: top_start(starts, glyphs(e.before)[-1], e.after),
            "D  the pair itself is end -> start (first mark ends a word, second begins the next)": lambda e: lifted(across, glyph(e.marks[0]), glyph(e.marks[1])) if len(e.marks) > 1 else None,
            "E  the pair the other way round is end -> start": lambda e: lifted(across, glyph(e.marks[-1]), glyph(e.marks[-2])) if len(e.marks) > 1 else None,
            "F  the pair stands together inside words, in its order": lambda e: lifted(inside, glyph(e.marks[0]), glyph(e.marks[1])) if len(e.marks) > 1 else None,
            "G  the pair stands together inside words, the other way round": lambda e: lifted(inside, glyph(e.marks[1]), glyph(e.marks[0])) if len(e.marks) > 1 else None,
            "H  the word BEFORE ends, the first mark begins what follows (word before -> first mark as a seam)": lambda e: lifted(across, glyphs(e.before)[-1], glyph(e.marks[0])),
            "I  the last mark ends, the word after begins (last mark -> first glyph of the word after)": lambda e: lifted(across, glyph(e.marks[-1]), glyphs(e.after)[0]),
            "J  the marks are the frame of the word after: it begins with the first mark and ends with the last": lambda e: (glyphs(e.after)[0] == glyph(e.marks[0]) and glyphs(e.after)[-1] == glyph(e.marks[-1]), "") if len(e.marks) > 1 else None,
            "K  the marks are the frame of the word before": lambda e: (glyphs(e.before)[0] == glyph(e.marks[0]) and glyphs(e.before)[-1] == glyph(e.marks[-1]), "") if len(e.marks) > 1 else None,
            "L  first mark and last mark are a common frame of words in the text (begins with, ends with)": lambda e: lifted(frame, glyph(e.marks[0]), glyph(e.marks[-1])) if len(e.marks) > 1 else None,
            "M  after the last mark the next word gets NO start (the marks are signs nothing is done after)": lambda e: lifted(bare_after, glyph(e.marks[-1]), "nic"),
        }
        beside(starts)
        reverse(starts)
        for name, reading in readings.items():
            told = [(example, reading(example)) for example in examples]
            judged = [(example, found) for example, found in told if found is not None and found[0] is not None]
            fits = [example for example, found in judged if found[0] is True]
            print(f"\n  {name}")
            print(f"     fits {len(fits)} of {len(judged)}: " + "  ".join(f"[{' '.join(example.marks)}]{verdict(found)}" for example, found in judged))


def flat(written: str) -> list[tuple[str, bool]]:
    """
    The items of a ring in order, each with whether it is a mark; a group of marks gives one item for a mark.
    """
    items, inside = [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token in "[]":
            inside = token == "["
            continue
        items.append((token, inside))
    return items


def beside(starts: dict) -> None:
    print("\n  reading A for every word of the rings: the start of the word is the commonest one of the text in that place")
    for ring, written in (("1", RING1), ("3", RING3), ("4", RING4)):
        items = flat(written)
        for name, step in (("the item before", -1), ("the item two before", -2), ("the item after (against the clock)", 1)):
            for kind in ("mark", "word"):
                judged = []
                for place, (word, is_mark) in enumerate(items):
                    state, state_is_mark = items[(place + step) % len(items)]
                    if is_mark or len(glyphs(word)) < 2 or state_is_mark != (kind == "mark"):
                        continue

                    found = top_start(starts, glyphs(state)[-1], word)
                    if found[0] is not None:
                        judged.append((state, word, found))
                fits = sum(found[0] for _, _, found in judged)
                print(f"     ring {ring}, end taken from {name}, a {kind}: fits {fits} of {len(judged)}  " + "  ".join(f"{state}>{word}{verdict(found)}" for state, word, found in judged))

    judged = [(sign, word, top_start(starts, glyphs(sign)[-1], word)) for sign, word in (line.split() for line in F66R.split("|"))]
    judged = [row for row in judged if row[2][0] is not None]
    print(f"     f66r, the sign before the line and the first word of the line: fits {sum(found[0] for _, _, found in judged)} of {len(judged)}  " + "  ".join(f"{sign}>{word}{verdict(found)}" for sign, word, found in judged))


def reverse(starts: dict) -> None:
    print(f"\n  from the text to the wheel: rules with at least {RULE_PAIRS} pairs and a start in at least {RULE_SHARE:.0%} of them, and the words of rings 1, 3 and 4 standing in that place")
    places = {}
    for ring, written in (("1", RING1), ("3", RING3), ("4", RING4)):
        items = flat(written)
        for place, (word, is_mark) in enumerate(items):
            if is_mark or len(glyphs(word)) < 2:
                continue

            state = items[place - 1][0]
            start, first = shape(glyphs(word))
            places.setdefault((glyphs(state)[-1], first), []).append((ring, state, word, start))

    rules = sorted(((sum(found.values()), key, found) for key, found in starts.items()), reverse=True)
    kept = on_wheel = agree = 0
    for total, (last, first), found in rules:
        start, times = found.most_common(1)[0]
        if total < RULE_PAIRS or times / total < RULE_SHARE:
            continue

        kept += 1
        here = places.get((last, first), [])
        on_wheel += bool(here)
        agree += bool(here) and all(wheel_start == start for _, _, _, wheel_start in here)
        shown = "  ".join(f"ring {ring}: {state} {word} ({'ANO' if wheel_start == start else 'ne, has ' + wheel_start})" for ring, state, word, wheel_start in here) or "not on the wheel"
        print(f"     after -{last:3} before {first:3}: {start:3} {times / total:4.0%} of {total:5}   {shown}")
    print(f"     {kept} rules; {on_wheel} have a place on the wheel; at {agree} of them every such place carries the start of the rule")


def groups(ring: str, written: str) -> list[Example]:
    items, marks = [], []
    tokens = written.replace("[", " [ ").replace("]", " ] ").split()
    inside = False
    for token in tokens:
        if token == "[":
            inside, marks = True, []
        elif token == "]":
            inside = False
            items.append(tuple(marks))
        elif inside:
            marks.append(token)
        else:
            items.append(token)
    return [Example(ring, item, items[place - 1], items[(place + 1) % len(items)]) for place, item in enumerate(items) if isinstance(item, tuple) and isinstance(items[place - 1], str) and isinstance(items[(place + 1) % len(items)], str)]


def glyphs(text: str) -> tuple[str, ...]:
    return (text,) if any(char.isdigit() for char in text) else corpus.glyphs_of(text, True)


def glyph(mark: str) -> str:
    return glyphs(mark)[-1]


def shape(word: tuple[str, ...]) -> tuple[str, str]:
    start, core, ending = word_parts.split(word)
    rest = core + ending
    return "".join(start) or "nic", rest[0] if rest else "-"


def top_start(starts: dict, last: str, word: str):
    start, first = shape(glyphs(word))
    found = starts.get((last, first), Counter())
    total = sum(found.values())
    if total < FLOOR:
        return None, ""
    best = found.most_common(1)[0][0]
    return best == start, f"{found[start] / total:.0%}"


def lifted(lifts: Lifts, one: str, other: str):
    value, times = lifts.of(one, other)
    if value is None:
        return None, ""
    return (True if value >= OFTEN and times >= FLOOR else False if value <= SELDOM else None), f"{value:.1f}x"


def verdict(found) -> str:
    return (" ANO " if found[0] else " ne ") + found[1]


class Lifts:
    def __init__(self, pairs) -> None:
        self.pairs = Counter(pairs)
        self.total = sum(self.pairs.values())
        self.ones, self.others = Counter(), Counter()
        for (one, other), times in self.pairs.items():
            self.ones[one] += times
            self.others[other] += times

    def of(self, one: str, other: str):
        if not self.ones[one] or not self.others[other]:
            return None, 0
        return self.pairs[one, other] * self.total / (self.ones[one] * self.others[other]), self.pairs[one, other]


class Example:
    def __init__(self, ring: str, marks: tuple[str, ...], before: str, after: str) -> None:
        self.ring, self.marks, self.before, self.after = ring, marks, before, after


if __name__ == "__main__":
    main()
