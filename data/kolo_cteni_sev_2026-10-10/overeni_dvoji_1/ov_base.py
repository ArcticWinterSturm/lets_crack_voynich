"""
Check of the reading 'dvoji' (the runs of rings 1 and 3 are written again on f66r, f86v5, f86v6): my own base.

Text      corpus/tokens.tsv, every locus. Form 'clean': the word as written with the extra letter of the line or
          paragraph start taken off (column stem); a word marked as noise breaks a run. Form 'bucket': column
          bucket_stem. Rings 1, 3 and 4 of f57v are left out of the table and put in as the task gives them.
Strip     The proposal's table, written anew here (not imported from the reader): the start of word_parts off,
          then on the rest the classes
             E  a run of e is one e            D  e d y at the end is e y       Y  d before the last y dropped
             K  t as k, cth as ckh             P  f as p, cfh as cph            B  sh as ch
             A  a + strokes + n or r, and a r, are one sign N
          Levels: raw (nothing), S (start off), strict (S E D K P), loose (strict B A Y), and strict plus one.
Merged    Only what a level says.
"""

from __future__ import annotations

import corpus
import word_parts
from lines import GLYPHS
from dataclasses import dataclass

RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin"
RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"
RINGS = {"R1": RING1, "R3": RING3, "R4": RING4}
RING_LOCI = {"2", "4", "5"}
LEVELS = {"raw": None, "S": "", "strict": "EDKP", "strict+A": "EDKPA", "strict+B": "EDKPB", "strict+Y": "EDKPY", "loose": "EDKPBAY"}
NAMED = ("f66r", "f86v5", "f86v6")


@dataclass(frozen=True)
class Word:
    text: str
    page: str
    locus: str
    kind: str
    hand: str
    mark: bool = False

    @property
    def where(self) -> str:
        return f"{self.page}.{self.locus}"


def book(form: str = "clean") -> list[list[Word | None]]:
    """
    Every locus of the book as a list of words, None where a word was dropped as noise; f57v rings left out.
    """
    lines: dict[tuple[str, str], list[Word | None]] = {}
    for token in corpus.tokens():
        if token.page == "f57v" and token.locus in RING_LOCI:
            continue

        line = lines.setdefault((token.page, token.locus), [])
        if token.noise != "-":
            line.append(None)
            continue

        for text in [token.stem] if form == "clean" else token.bucket_stem.split():
            line.append(Word(text, token.page, token.locus, token.kind, token.hand))
    return [line for line in lines.values() if any(word is not None for word in line)]


def wheel() -> dict[str, list[Word]]:
    return {ring: [Word(item.strip("[]"), "f57v", ring, "C", "1", item.startswith("[")) for item in written.split()] for ring, written in RINGS.items()}


def stripped(word: str, level: str) -> str:
    classes = LEVELS[level]
    signs = (word,) if any(char.isdigit() for char in word) else tuple(GLYPHS.findall(word))
    if classes is None:
        return "".join(signs)

    start, core, ending = word_parts.split(signs)
    rest = list(core + ending)
    if "E" in classes:
        rest = [sign for at, sign in enumerate(rest) if sign != "e" or at == 0 or rest[at - 1] != "e"]
    if "D" in classes and rest[-3:] == ["e", "d", "y"]:
        del rest[-2]
    if "Y" in classes and len(rest) >= 3 and rest[-2:] == ["d", "y"]:
        del rest[-2]
    swaps = {}
    if "K" in classes:
        swaps.update({"t": "k", "cth": "ckh"})
    if "P" in classes:
        swaps.update({"f": "p", "cfh": "cph"})
    if "B" in classes:
        swaps["sh"] = "ch"
    rest = [swaps.get(sign, sign) for sign in rest]
    if "A" in classes:
        out, at = [], 0
        while at < len(rest):
            if rest[at] == "a" and at + 2 < len(rest) and set(rest[at + 1]) == {"i"} and rest[at + 2] in ("n", "r"):
                out.append("N")
                at += 3
            elif rest[at] == "a" and at + 1 < len(rest) and rest[at + 1] == "r":
                out.append("N")
                at += 2
            else:
                out.append(rest[at])
                at += 1
        rest = out
    return "".join(rest)


KEYS: dict[tuple[str, str], str] = {}


def key(word: str, level: str) -> str:
    if (word, level) not in KEYS:
        KEYS[word, level] = stripped(word, level)
    return KEYS[word, level]


def runs(line: list[Word | None], length: int = 3) -> list[list[Word]]:
    """
    Every run of neighbouring words of a line with no mark and no dropped word between them.
    """
    return [line[at : at + length] for at in range(len(line) - length + 1) if all(word is not None and not word.mark for word in line[at : at + length])]


def page_order(lines: list[list[Word | None]]) -> list[str]:
    return list(dict.fromkeys(next(word for word in line if word is not None).page for line in lines))
