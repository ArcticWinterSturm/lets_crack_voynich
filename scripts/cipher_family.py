"""
Could a compact cipher built on the three parts of the word make the manuscript? (RemoteFox, 2 Oct 2026)

Five ciphers that take a text and write words of beginning + core + ending, none of them longer than about
twice the input, and one control:
- pairs: a word is two letters, the first gives the core from a fixed ring, the second the ending from a disc
  turned once a sheet; the beginning follows the last glyph of the word before (images/mechanismus/m1_kotouce.svg),
- syllables: a word is a syllable, its onset with the vowel gives the core (from all the cores of Voynich B by
  frequency) and what follows the vowel gives the ending from the disc,
- triples: a word is three letters, core, ending and beginning,
- consonants: the vowels are left out and the consonants go in pairs,
- both turn: pairs, but the ring of cores is turned by the ending just written and the disc of endings by the
  core just written,
- syllables, both turn: the syllable cipher with both rings turned after every word,
- syllables, step in line: both rings move on by one place with every word of the line and start again on a new line,
- syllables, running key: both rings are set by another text read alongside (here the same text much further on),
- syllables, key from input: both rings are set by the syllable written just before, as it was in the input,
- indicator: a word is one letter; the scribe picks the core freely (a few favourites, often the one just used)
  and the core says which alphabet the ending is written in,
- syllables, key on a quarter / a half / three quarters: the running key is used only for that share of the words,
- syllables, fillers: after every other syllable on average a word without meaning from the four commonest cores,
- syllables, line by leaps: the syllables of a line are written the even ones first, then the odd ones,
- first syllables: only the first syllable of every word of the text is written, the disc turned once a sheet,
- syllables, two discs: a word is a front piece, a count of e (none, e, ee) and a back piece; the two discs carry
  the seventeen commonest front pieces and back pieces of the manuscript (scripts/slot_rings.py). What stands
  before the first vowel of the syllable picks the front piece, the rest of the syllable picks one of the
  3 x 17 pairs of count and back piece; the back disc is turned once a sheet (images/mechanismus/m7_dva_kotouce.svg),
- syllables, two discs, both turn: the same, but after every word the front disc is turned by the back piece just
  written and the back disc by the front piece just written,
- shuffled: pairs over the letters of the text shuffled, a cipher of nothing.
For one text of every language group: the facts of scripts/facts.py passed, the gain from the previous word on
whole words and on cores alone, the share of written words that stand in Voynich B, and the length of the
output in glyphs per letter of the input; and two traces a state would leave: what the ending of a word says
about the core of the next word and what the place in the line says about the ending (bits, above the same words
shuffled inside blocks of 300), and the share of the words that the four commonest cores make. And the variety
of the output: the different words among the first 10 000 and among all 20 000 written words, and the share of
the different words that stand only once.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cipher_family.py
"""

from __future__ import annotations

import sys
import math
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from facts import Context
from core_gain import gain
from core_gain import cores
from lm_gain import read_text
from collections import Counter
from slot_rings import settings
from multiprocessing import Pool
from word_parts import split
from rotating_web import mutual
from rotating_web import shuffled
from syllable_id import syllabify
from lines import voynich_paragraphs

CORES = ["", "k", "ch", "t", "sh", "kch", "tch", "lk", "l", "s", "cth", "lch", "d", "pch", "r", "ckh", "che", "ke"]
ENDINGS = ["or", "ol", "o", "l", "r", "ar", "al", "am", "n", "ain", "aiin", "aiiin", "y", "dy", "ey", "eey", "edy", "eedy"]
BEGINNINGS = ["", "o", "qo", "d", "y", "s"]
SEAM = {"y": "qo", "n": "o", "l": "o", "r": "o", "s": "o", "m": "o"}
VOWELS = "aeiouy"
CIPHERS = ("pairs", "syllables", "triples", "consonants", "both turn", "syllables, both turn", "syllables, step in line", "syllables, running key", "syllables, key from input", "shuffled", "indicator", "syllables, key on a quarter", "syllables, key on a half", "syllables, key on three quarters", "syllables, fillers", "syllables, line by leaps", "first syllables", "syllables, two discs", "syllables, two discs, both turn")
OUTPUT = 20000
SHEET = 300
LINE = 10
PARAGRAPH = 8
GAIN = "word-bigram gain (bits)"


def main() -> None:
    for language in "AB":
        seam, spot, head = traces(voynich_paragraphs(language))
        print(f"  Voynich {language}: ending -> next core {seam:.3f}, place in line -> ending {spot:.3f}, four commonest cores {head:.0%} of the words", flush=True)
        running = ["".join(w) for p in voynich_paragraphs(language) for line in p for w in line]
        print(f"  Voynich {language}: {len(running)} words; " + "; ".join(f"first {size}: {kinds} different words, {once:.0%} of them stand once" for size, kinds, once in variety(running)), flush=True)
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    chosen = [c for c in CIPHERS if c in sys.argv[1:]] or CIPHERS
    jobs = [(name, cipher) for name in sorted(groups.values()) for cipher in chosen]
    with Pool(3) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    for cipher in CIPHERS:
        mine = [r for r in rows if r[1] == cipher]
        if not mine:
            continue
        passed = [r[2] for r in mine]
        often = Counter(f for r in mine for f in r[3])
        common = [f"{f} ({n})" for f, n in often.most_common() if n > len(mine) / 2]
        best = max(mine, key=lambda r: r[2])
        print(f"\n  {cipher}: {len(mine)} texts", flush=True)
        print(f"     facts passed of {len(FACTS)}: median {statistics.median(passed)}, best {best[2]} ({best[0][:30]})")
        print(f"     word gain: median {statistics.median(r[4] for r in mine):.3f}, lowest {min(r[4] for r in mine):.3f}, at most 0.025 in {sum(r[4] <= 0.025 for r in mine)}")
        print(f"     core gain: median {statistics.median(r[5] for r in mine):.3f}, lowest {min(r[5] for r in mine):.3f}, at most 0.005 in {sum(r[5] <= 0.005 for r in mine)}")
        print(f"     written words found in Voynich B: median {statistics.median(r[6] for r in mine):.0%}")
        print(f"     glyphs per letter of the input: median {statistics.median(r[7] for r in mine):.2f}")
        print(f"     ending -> next core: median {statistics.median(r[8] for r in mine):.3f}, lowest {min(r[8] for r in mine):.3f}")
        print(f"     place in line -> ending: median {statistics.median(r[9] for r in mine):.3f}, lowest {min(r[9] for r in mine):.3f}")
        print(f"     four commonest cores: median {statistics.median(r[10] for r in mine):.0%} of the words, highest {max(r[10] for r in mine):.0%}")
        for k, size in enumerate((OUTPUT // 2, OUTPUT)):
            print(f"     different words in the first {size}: median {statistics.median(r[11][k][1] for r in mine)}, lowest {min(r[11][k][1] for r in mine)}, highest {max(r[11][k][1] for r in mine)}; of them standing once: median {statistics.median(r[11][k][2] for r in mine):.0%}")
        print(f"     fails in more than half: {', '.join(common)}")


def run(job: tuple[str, str]) -> tuple | None:
    name, cipher = job
    plain = [w for w in read_text(name) if w]
    letters = [c for w in plain for c in w]
    latin = sum(c in "abcdefghijklmnopqrstuvwxyz" for c in letters[:20000]) > 18000
    if ("syllables" in cipher or cipher == "consonants") and not latin:
        return None
    rng = random.Random(name + cipher)
    written, used = write(cipher, plain, letters, rng)
    if len(written) < OUTPUT:
        return None
    words = [tuple(GLYPHS.findall(w)) for w in written]
    lines = [words[i : i + LINE] for i in range(0, len(words), LINE)]
    paragraphs = [lines[i : i + PARAGRAPH] for i in range(0, len(lines), PARAGRAPH)]
    context = Context(paragraphs)
    failed, values = [], {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)
    known = {"".join(w) for p in voynich_paragraphs("B") for line in p for w in line}
    found = sum(w in known for w in written) / len(written)
    return name, cipher, len(FACTS) - len(failed), failed, values[GAIN], gain(cores(paragraphs)), found, sum(len(w) for w in words) / used, *traces(paragraphs), variety(written)


def write(cipher: str, plain: list[str], letters: list[str], rng: random.Random) -> tuple[list[str], int]:
    if "two discs" in cipher:
        return write_discs(cipher, plain, rng)
    if cipher == "first syllables":
        units = [halves(syllabify(w, VOWELS)[0]) for w in plain]
        size = 2
    elif cipher.startswith("syllables"):
        units = [halves(s) for w in plain for s in syllabify(w, VOWELS)]
        size = 2
        if cipher.endswith("line by leaps"):
            units = [u for i in range(0, len(units), LINE) for u in units[i : i + LINE][::2] + units[i : i + LINE][1::2]]
    elif cipher == "indicator":
        common = {c for c, _ in Counter(letters).most_common(len(CORES))}
        units = [(c, c) for c in letters if c in common]
        size = 1
    else:
        if cipher == "consonants":
            letters = [c for c in letters if c not in VOWELS]
        if cipher == "shuffled":
            letters = list(letters)
            rng.shuffle(letters)
        common = {c for c, _ in Counter(letters).most_common(len(CORES))}
        letters = [c for c in letters if c in common]
        size = 3 if cipher == "triples" else 2
        units = [tuple(letters[i : i + size]) for i in range(0, len(letters) - size + 1, size)]
    units = units[:OUTPUT]
    rank = [ranking([u[k] for u in units]) for k in range(len(units[0]))]
    place = {x: i for i, x in enumerate(sorted(rank[1]))}
    ring = stock() if "syllables" in cipher else CORES
    share = {"quarter": 0.25, "half": 0.5, "three quarters": 0.75}.get(cipher.split("key on a ")[-1].replace("key on ", ""), 1.0)
    habit = [0.3, 0.22, 0.13, 0.13, 0.08] + [0.14 / 13] * 13
    out, key, core, ending = [], 0, "", "or"
    for i, unit in enumerate(units):
        if i % SHEET == 0:
            key = rng.randrange(len(ENDINGS))
        turn = (0, 0)
        if cipher.endswith("both turn"):
            turn = (ENDINGS.index(ending), ring.index(core))
        if cipher.endswith("step in line"):
            turn = (i % LINE, i % LINE)
        if "key on" in cipher and rng.random() < share:
            other = units[(i + 7919) % len(units)]
            turn = (rank[0][other[0]], place[other[1]])
        if cipher.endswith("running key"):
            other = units[(i + 7919) % len(units)]
            turn = (rank[0][other[0]], place[other[1]])
        if cipher.endswith("key from input") and i:
            turn = (rank[0][units[i - 1][0]], place[units[i - 1][1]])
        if cipher == "indicator":
            core = core if i and rng.random() < 0.25 else rng.choices(CORES, habit)[0]
            turn = (0, 5 * CORES.index(core))
        else:
            core = ring[(rank[0][unit[0]] + turn[0]) % len(ring)]
        ending = ENDINGS[(place[unit[1]] + turn[1] + key) % len(ENDINGS)]
        if cipher == "triples":
            begin = BEGINNINGS[rank[2][unit[2]] % len(BEGINNINGS)]
        else:
            begin = SEAM.get(out[-1][-1], "") if out and i % LINE and core[:1] in ("k", "t") else ""
        out.append(begin + core + ending)
        if cipher.endswith("fillers") and rng.random() < 0.5:
            out.append(rng.choice(CORES[:4]) + rng.choice(ENDINGS))
        if len(out) >= OUTPUT:
            units = units[: i + 1]
            break
    used = sum(len(x) for u in units for x in u) if "syllables" in cipher else len(units) * size
    out = out[:OUTPUT]
    return out, used


def write_discs(cipher: str, plain: list[str], rng: random.Random) -> tuple[list[str], int]:
    """
    The commonest onset gets the commonest front piece and so on down both lists; onsets beyond the seventeenth
    and rests beyond the fifty-first wrap around. A setting that would write nothing takes the next place of the
    back disc.
    """
    front, back = settings()
    units = [onset(s) for w in plain for s in syllabify(w, VOWELS)][:OUTPUT]
    rank = [ranking([u[k] for u in units]) for k in (0, 1)]
    out, key, turn = [], 0, (0, 0)
    for i, (head, rest) in enumerate(units):
        if i % SHEET == 0:
            key = rng.randrange(len(back))
        place = rank[1][rest] % (3 * len(back))
        a = (rank[0][head] + turn[0]) % len(front)
        b = (place + turn[1] + key) % len(back)
        count = "e" * (place // len(back))
        if not front[a] + count + back[b]:
            b = (b + 1) % len(back)
        out.append(front[a] + count + back[b])
        if cipher.endswith("both turn"):
            turn = (b, a)
    return out, sum(len(head) + len(rest) for head, rest in units)


def variety(written: list[str]) -> list[tuple[int, int, float]]:
    out = []
    for size in (OUTPUT // 2, OUTPUT):
        seen = Counter(written[:size])
        out.append((min(size, len(written)), len(seen), sum(n == 1 for n in seen.values()) / len(seen)))
    return out


def traces(paragraphs: list) -> tuple[float, float, float]:
    lines = [[("".join(split(w)[1]), "".join(split(w)[2])) for w in line] for p in paragraphs for line in p if line]
    blocks = [lines[i : i + SHEET // LINE] for i in range(0, len(lines), SHEET // LINE)]
    rng = random.Random(1)
    real = seam_and_place(blocks)
    mixed = [seam_and_place(shuffled(blocks, rng)) for _ in range(5)]
    seen = Counter(core for line in lines for core, _ in line)
    head = sum(n for _, n in seen.most_common(4)) / sum(seen.values())
    return real[0] - statistics.mean(m[0] for m in mixed), real[1] - statistics.mean(m[1] for m in mixed), head


def seam_and_place(blocks: list) -> tuple[float, float]:
    seam = Counter((a[1], b[0]) for block in blocks for line in block for a, b in zip(line, line[1:]))
    spot = Counter((min(k, LINE - 1), w[1]) for block in blocks for line in block for k, w in enumerate(line))
    return mutual(seam), mutual(spot)


def halves(syllable: str) -> tuple[str, str]:
    cut = max((i + 1 for i, c in enumerate(syllable) if c in VOWELS), default=len(syllable))
    return syllable[:cut], syllable[cut:]


def onset(syllable: str) -> tuple[str, str]:
    cut = next((i for i, c in enumerate(syllable) if c in VOWELS), len(syllable))
    return syllable[:cut], syllable[cut:]


def stock() -> list[str]:
    seen = Counter(core for line in cores(voynich_paragraphs("B")) for core in line)
    return [core.strip("-") for core, _ in seen.most_common()]


def ranking(values: list) -> dict:
    return {x: i for i, (x, _) in enumerate(Counter(values).most_common())}


if __name__ == "__main__":
    main()
