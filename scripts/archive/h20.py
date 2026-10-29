"""
H20: a word template generator built from the measured Voynich facts, applied to Italian.

Word = prefix + core + ending:
- core: the consonants of the word; an empty core (e, a, o, ...) becomes the filler gallows "k",
- ending: a fixed multi-glyph ending chosen by the word's last sound,
- prefix: chosen by the previous word's ending inside the line (sandhi), by the core's first
  glyph at the start of a line.
Lines hold whole clauses; the last word of a line may get the abbreviation ending "am".

Scored with facts.py. Passing many facts shows such a system is sufficient, not that it is the one.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/h20.py
"""

from __future__ import annotations

import re
import random
from pathlib import Path
from facts import FACTS
from facts import score
from composite import layout
from markov_match import plain_words

VOWELS = set("aeiouàèéìòóù")
ENDINGS = {
    "a": ("a", "i", "n"),
    "e": ("e", "d", "y"),
    "i": ("e", "e", "y"),
    "o": ("o", "l"),
    "u": ("a", "r"),
    "à": ("a", "l"),
    "è": ("e", "y"),
    "é": ("e", "y"),
    "ì": ("e", "e", "y"),
    "ò": ("o", "r"),
    "ó": ("o", "r"),
    "ù": ("a", "r"),
}
CONSONANT_ENDING = ("y",)
SANDHI = {"y": (("q", "o"), 0.6), "n": (("o",), 0.45), "l": ((), 0.0), "r": ((), 0.0)}
LINE_START = {"k": ("y",), "t": ("y",), "c": ("d",), "d": ("s",)}
PREFIXABLE = set("ptcbglrqk")
VOICING = {"b": "p", "d": "t", "g": "c", "v": "f", "z": "s", "q": "c", "k": "c", "h": "c"}
EPENTHESIS = {
    "y": ((), 0.12, ("o",), 0.29, ("q", "o"), 0.59),
    "n": ((), 0.03, ("o",), 0.74, ("q", "o"), 0.23),
    "r": ((), 0.09, ("o",), 0.70, ("q", "o"), 0.21),
    "l": ((), 0.42, ("o",), 0.33, ("q", "o"), 0.25),
    "m": ((), 0.30, ("o",), 0.40, ("q", "o"), 0.30),
}

Glyphs = tuple[str, ...]


def main() -> None:
    clauses = [plain_words(c) for c in re.split(r"[.;:?!,]", Path("italian_boccaccio.txt").read_text())]
    clauses = [c for c in clauses if c][:9000]
    variants = {
        f"stressed cap {cap} s{strength}{' ep' if ep else ''}": dict(core_cap=cap, ending_mode="stressed", sandhi_strength=strength, epenthesis=ep)
        for cap in (None, 3)
        for strength in (0.6, 1.0)
        for ep in (False, True)
    }
    results = {name: score(generate(clauses, random.Random(7), **options)) for name, options in variants.items()}
    print(f"  {'variant':<20}{'passed':>8}" + "".join(f"{f.name[:12]:>13}" for f in FACTS))
    for name in variants:
        r = results[name]
        cells = "".join(f"{r[f.name][0]:9.2f}{'+' if r[f.name][1] else ' ':<4}" for f in FACTS)
        print(f"  {name:<20}{sum(ok for _, ok in r.values()):>5}/13" + cells)


def generate(
    clauses: list[list[str]],
    rng: random.Random,
    sandhi: bool = True,
    filler: bool = True,
    marks: bool = True,
    core_cap: int | None = None,
    ending_mode: str = "vowel",
    sandhi_strength: float = 1.0,
    epenthesis: bool = False,
    merge_voicing: bool = False,
) -> list:
    paragraphs = layout([[tuple(w) for w in c] for c in clauses])
    output = []
    for paragraph in paragraphs:
        new_paragraph = []
        for line_index, line in enumerate(paragraph):
            new_line = []
            for word in line:
                core, ending = encode("".join(word), filler, core_cap, ending_mode, rng, merge_voicing)
                prefix = ()
                if new_line and sandhi and epenthesis:
                    prefix = epenthesis_prefix(new_line[-1][-1], core, rng)
                elif new_line and sandhi:
                    prefix = sandhi_prefix(new_line[-1][-1], rng, sandhi_strength)
                new_line.append(prefix + core + ending)

            if marks and line_index > 0:
                first = new_line[0]
                new_line[0] = LINE_START.get(first[0], ("o",)) + first
            if marks and rng.random() < 0.3:
                last = new_line[-1]
                new_line[-1] = last[: -len(ending_of(last))] + ("a", "m")
            new_paragraph.append(new_line)
        output.append(new_paragraph)

    return output


def encode(word: str, filler: bool, core_cap: int | None, ending_mode: str, rng: random.Random, merge_voicing: bool = False) -> tuple[Glyphs, Glyphs]:
    """
    Core = consonants (optionally cut to the first core_cap - 1 and the last one); ending by the
    last sound ("vowel"), by a coarse two-way class ("coarse"), or drawn at random ("stamp").
    """
    core = tuple(VOICING.get(c, c) for c in word if c not in VOWELS) if merge_voicing else tuple(c for c in word if c not in VOWELS)
    cap = core_cap if core_cap != 23 else (2 if hash(word) % 2 else 3)
    if cap and len(core) > cap:
        core = core[: cap - 1] + core[-1:]
    if not core and filler:
        core = ("k",)

    if ending_mode == "stressed":
        ending = ENDINGS.get(stressed_vowel(word) or "", CONSONANT_ENDING)
    elif ending_mode == "vowel":
        ending = ENDINGS.get(word[-1], CONSONANT_ENDING)
    elif ending_mode == "coarse":
        ending = ("e", "d", "y") if word[-1] in "aeèé" else ("a", "i", "n")
    else:
        ending = rng.choice((("e", "d", "y"), ("e", "d", "y"), ("a", "i", "n"), ("o", "l"), ("a", "r"), ("y",), ("e", "e", "y")))
    return core, ending


def stressed_vowel(word: str) -> str | None:
    """
    The stressed vowel of an Italian word: the last accented one if written, else the penultimate vowel.
    """
    plain = {"à": "a", "è": "e", "é": "e", "ì": "i", "í": "i", "ò": "o", "ó": "o", "ù": "u"}
    accented = [plain[c] for c in word if c in plain]
    if accented:
        return accented[-1]
    vowels = [c for c in word if c in VOWELS]
    if not vowels:
        return None
    return vowels[-2] if len(vowels) >= 2 else vowels[-1]


def sandhi_prefix(previous_last: str, rng: random.Random, strength: float) -> Glyphs:
    prefix, probability = SANDHI.get(previous_last, ((), 0.0))
    return prefix if rng.random() < probability * strength else ()


def epenthesis_prefix(previous_last: str, core: Glyphs, rng: random.Random) -> Glyphs:
    """
    Only cores starting with a consonant of the prefixable class alternate: bare / o- / qo-,
    in the proportions measured for Voynich B k-stems after each previous final glyph.
    """
    if core[0] not in PREFIXABLE:
        return ()
    bare, p_bare, o, p_o, qo, p_qo = EPENTHESIS.get(previous_last, EPENTHESIS["m"])
    return rng.choices((bare, o, qo), (p_bare, p_o, p_qo))[0]


def ending_of(word: Glyphs) -> Glyphs:
    for ending in sorted(set(ENDINGS.values()) | {CONSONANT_ENDING}, key=len, reverse=True):
        if word[-len(ending) :] == ending and len(word) > len(ending):
            return ending
    return word[-1:]


if __name__ == "__main__":
    main()
