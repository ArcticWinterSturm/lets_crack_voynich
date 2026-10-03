"""
Ciphers built on the row of seventeen marks of f57v: do they make the manuscript? (RemoteFox, 2 Oct 2026)

The row of f57v has seventeen marks, so the alphabet has seventeen letters and a written word is two of them:
the first letter gives the front piece, the second the back piece, and the count of e between them says where
a word of the input ends (none: no end here, e: after the pair, ee: between the two letters, eee: the second
letter is a filler). Seventeen front pieces and seventeen back pieces are the commonest of Voynich B that can
be read back without doubt (1156 words with none to three e, checked below). Four devices over that stock and the bare table:
- table: a sheet of 17 x 17, row by the first letter, column by the second, no state,
- quarters (M8): a wheel with four stops k, t, p, f; the tall glyph the scribe writes into a word (his own
  choice) says at which stop the next word is read,
- line marks (M9): a strip that slides by 0 to 5 places; the stop moves on with every line through the six
  marks of the column of f49v and the mark is written as the first glyph of the line,
- counting on (M10): a wheel with a pointer; a letter is a count of steps and the wheel is turned on from
  where it stopped, so the front piece depends on the back piece before it,
- headwords (M11): the table with a column of seventeen whole words for the seventeen commonest words of the
  input (the words of the column of f66r and of the rings of f57v), the rest spelled by the table.
For one text of every language group the measures of scripts/cipher_family.py, the count of different words
and how often the first glyph of a line stands again below itself. On every third text every cipher is run
again over the same letters shuffled, and the table once more without the count of e, to see what the count
adds. The layouts of the tables are made up.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cipher_marks.py
"""

from __future__ import annotations

import re
import math
import random
import statistics
from facts import FACTS
from pathlib import Path
from lines import GLYPHS
from facts import Context
from core_gain import gain
from core_gain import cores
from lm_gain import read_text
from cipher_family import GAIN
from cipher_family import LINE
from functools import lru_cache
from collections import Counter
from cipher_family import OUTPUT
from cipher_family import traces
from multiprocessing import Pool
from cipher_family import PARAGRAPH
from lines import voynich_paragraphs

FRONT = ("ch", "qok", "ok", "", "k", "s", "chckh", "yk", "lch", "lk", "olk", "qo", "qokch", "okch", "kch", "ol", "r")
BACK = ("dy", "y", "ain", "ar", "al", "ol", "l", "r", "or", "am", "n", "o", "s", "d", "ary", "aly", "ody")
SIZE = len(FRONT)
TALL = "ktpf"
HABIT = (0.5, 0.3, 0.12, 0.08)
STOPS = (0, 4, 9, 13)
CYCLE = "poryes"
HEADWORDS = ("sals", "dary", "salf", "fary", "qotesy", "doly", "saiin", "qolsa", "raral", "soefchees", "rkedam", "ofol", "daiir", "opaiin", "shkeal", "sher", "okeeod")
CIPHERS = ("table", "quarters", "line marks", "counting on", "headwords")
BARE = "table without the count of e"
NEEDED = 46000
THIRD = 3


def main() -> None:
    check()
    for language in "AB":
        paragraphs = voynich_paragraphs(language)
        seam, spot, head = traces(paragraphs)
        words = ["".join(w) for p in paragraphs for line in p for w in line]
        below, second = column([line for p in paragraphs for line in p if line])
        print(f"  Voynich {language}: ending -> next core {seam:.3f}, place in line -> ending {spot:.3f}, four commonest cores {head:.0%}, different words in the first {min(len(words), OUTPUT)}: {len(set(words[:OUTPUT]))}, first glyph of a line the same one line below {below:.2f} and two below {second:.2f} of what chance gives", flush=True)
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = sorted(groups.values())
    jobs = [(name, cipher, False) for name in names for cipher in CIPHERS]
    jobs += [(name, cipher, True) for name in names[::THIRD] for cipher in CIPHERS] + [(name, BARE, False) for name in names[::THIRD]]
    with Pool(3) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    table = []
    for mixed in (False, True):
        for cipher in CIPHERS + (BARE,):
            mine = [r[3:] for r in rows if r[1] == cipher and r[2] == mixed]
            if not mine:
                continue
            title = cipher + (", letters shuffled" if mixed else "")
            often = Counter(f for r in mine for f in r[1])
            common = [f"{f} ({n})" for f, n in often.most_common() if n > len(mine) / 2]
            middle = [statistics.median(r[k] for r in mine) for k in (0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]
            table.append((title, len(mine), middle))
            print(f"\n  {title}: {len(mine)} texts", flush=True)
            print(f"     facts passed of {len(FACTS)}: median {middle[0]}, best {max(r[0] for r in mine)}")
            print(f"     word gain: median {middle[1]:.3f}, lowest {min(r[2] for r in mine):.3f}, at most 0.025 in {sum(r[2] <= 0.025 for r in mine)}")
            print(f"     core gain: median {middle[2]:.3f}, lowest {min(r[3] for r in mine):.3f}, at most 0.005 in {sum(r[3] <= 0.005 for r in mine)}")
            print(f"     written words found in Voynich B: median {middle[3]:.0%}")
            print(f"     glyphs per letter of the input: median {middle[4]:.2f}, highest {max(r[5] for r in mine):.2f}")
            print(f"     ending -> next core: median {middle[5]:.3f}, lowest {min(r[6] for r in mine):.3f}, highest {max(r[6] for r in mine):.3f}")
            print(f"     place in line -> ending: median {middle[6]:.3f}, highest {max(r[7] for r in mine):.3f}")
            print(f"     four commonest cores: median {middle[7]:.0%} of the words, lowest {min(r[8] for r in mine):.0%}, highest {max(r[8] for r in mine):.0%}")
            print(f"     different words in {OUTPUT}: median {middle[8]:.0f}, highest {max(r[9] for r in mine)}")
            print(f"     first glyph of a line the same one line below {middle[9]:.2f} and two below {middle[10]:.2f} of what chance gives")
            print(f"     fails in more than half: {', '.join(common)}")
    print(f"\n  {'cipher':<34}{'texts':>6}{'facts':>7}{'words':>8}{'cores':>8}{'in B':>6}{'length':>8}{'end>core':>10}{'place':>8}{'4 cores':>9}{'different':>11}{'below':>7}{'2 below':>9}")
    for title, count, m in table:
        print(f"  {title:<34}{count:>6}{m[0]:>7}{m[1]:>8.3f}{m[2]:>8.3f}{m[3]:>6.0%}{m[4]:>8.2f}{m[5]:>10.3f}{m[6]:>8.3f}{m[7]:>9.0%}{m[8]:>11.0f}{m[9]:>7.2f}{m[10]:>9.2f}")


def check() -> None:
    """
    Every cipher read back: the grid has no word with two readings and a sample comes out as it went in.
    """
    assert len(grid(FRONT, BACK)) == SIZE * SIZE * 4
    assert not set(HEADWORDS) & set(grid(FRONT, BACK))
    rng = random.Random(7)
    words = [[rng.randrange(SIZE) for _ in range(rng.randrange(2, 9))] for _ in range(400)]
    flat = [x for w in words for x in w]
    assert unpairs([step[2:5] for step in table(words)]) == words
    made = quarters(words, lambda: rng.choices(TALL, HABIT)[0])
    assert unpairs(read_quarters([step[0] for step in made])) == words
    made = line_marks(words)
    assert unpairs(read_line_marks([step[0] for step in made])) == words
    made = counting(words)
    assert unpairs(read_counting([step[0] for step in made])) == words
    book = {tuple(w): HEADWORDS[i] for i, w in enumerate(words[:SIZE])}
    made = headwords(words, book)
    assert [x for w in read_headwords([step[0] for step in made], book) for x in w] == flat
    print(f"  read back: all five ciphers return the input; {SIZE * SIZE * 4} words of the table, none with two readings", flush=True)


def run(job: tuple[str, str, bool]) -> tuple | None:
    name, cipher, mixed = job
    plain = [w for w in read_text(name) if w]
    rng = random.Random(name + cipher + str(mixed))
    written, used = write(cipher, plain, mixed, rng)
    if len(written) < OUTPUT:
        return None
    return name, cipher, mixed, *measure(written, used)


def write(cipher: str, plain: list[str], mixed: bool, rng: random.Random) -> tuple[list[str], int]:
    seen = Counter(c for w in plain for c in w)
    number = {c: i for i, (c, _) in enumerate(seen.most_common(SIZE))}
    words, count = [], 0
    for word in plain:
        numbers = [number[c] for c in word if c in number]
        if numbers:
            words.append(numbers)
            count += len(numbers)
        if count > NEEDED:
            break
    if mixed:
        flat = [x for w in words for x in w]
        rng.shuffle(flat)
        cuts = [0]
        for w in words:
            cuts.append(cuts[-1] + len(w))
        words = [flat[a:b] for a, b in zip(cuts, cuts[1:])]
    if cipher == "table":
        made = table(words)
    elif cipher == BARE:
        made = [(FRONT[a] + BACK[b], used) for _, used, a, b, _ in table(words)]
    elif cipher == "quarters":
        made = quarters(words, lambda: rng.choices(TALL, HABIT)[0])
    elif cipher == "line marks":
        made = line_marks(words)
    elif cipher == "counting on":
        made = counting(words)
    else:
        often = Counter(tuple(w) for w in words)
        made = headwords(words, {w: HEADWORDS[i] for i, (w, _) in enumerate(often.most_common(len(HEADWORDS)))})
    made = made[:OUTPUT]
    return [merged(step[0]) for step in made], sum(step[1] for step in made)


def measure(written: list[str], used: int) -> tuple:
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
    found = sum(w in known() for w in written) / len(written)
    return len(FACTS) - len(failed), failed, values[GAIN], gain(cores(paragraphs)), found, sum(len(w) for w in words) / used, *traces(paragraphs), len(set(written)), *column(lines)


@lru_cache(maxsize=None)
def known() -> frozenset[str]:
    return frozenset("".join(w) for p in voynich_paragraphs("B") for line in p for w in line)


def merged(word: str) -> str:
    """
    The word in the alphabet the measures use: t as k, f as p, sh as ch and a run of i as one.
    """
    return re.sub("i+", "i", word.replace("sh", "ch").replace("t", "k").replace("f", "p"))


def column(lines: list) -> tuple[float, float]:
    """
    How often the first glyph of a line stands again one line and two lines below, as a share of what its
    frequencies alone would give.
    """
    first = [line[0][0] for line in lines if line and line[0]]
    seen = Counter(first)
    chance = sum((n / len(first)) ** 2 for n in seen.values())
    below = sum(a == b for a, b in zip(first, first[1:])) / (len(first) - 1)
    second = sum(a == b for a, b in zip(first, first[2:])) / (len(first) - 2)
    return below / chance, second / chance


def pairs(words: list[list[int]]) -> list[tuple[int, int, int]]:
    """
    The letters two by two with the count of e: 0 no end of a word here, 1 a word ends after the pair, 2 a word
    ends between the two letters, 3 the second letter is a filler (the last letter left alone).
    """
    flat = [(x, k == len(w) - 1) for w in words for k, x in enumerate(w)]
    out = [(a, b, 2 if cut else 1 if end else 0) for (a, cut), (b, end) in zip(flat[::2], flat[1::2])]
    if len(flat) % 2:
        out.append((flat[-1][0], flat[-1][0], 3))
    return out


def unpairs(steps: list[tuple[int, int, int]]) -> list[list[int]]:
    """
    The words back from the pairs; a word of one letter inside a pair stays glued to the word after it.
    """
    words, word = [], []
    for a, b, n in steps:
        word.append(a)
        if n in (2, 3):
            words.append(word)
            word = []
        if n < 3:
            word.append(b)
        if n == 1:
            words.append(word)
            word = []
    return words + ([word] if word else [])


@lru_cache(maxsize=None)
def grid(front: tuple[str, ...], back: tuple[str, ...]) -> dict[str, tuple[int, int, int]]:
    return {f + "e" * n + b: (i, j, n) for i, f in enumerate(front) for j, b in enumerate(back) for n in range(4)}


def table(words: list[list[int]], front: tuple = FRONT, back: tuple = BACK) -> list[tuple]:
    return [(front[a] + "e" * n + back[b], 1 if n == 3 else 2, a, b, n) for a, b, n in pairs(words)]


def quarters(words: list[list[int]], choose, front: tuple = FRONT, back: tuple = BACK, stop: int = 0) -> list[tuple]:
    out = []
    for a, b, n in pairs(words):
        piece = front[(a + STOPS[stop]) % SIZE]
        tall = choose() if has_tall(piece) else ""
        word = piece.replace("k", tall or "k", 1) + "e" * n + back[(b + STOPS[stop]) % SIZE]
        out.append((word, 1 if n == 3 else 2, a, b, n, stop, tall))
        stop = TALL.index(tall) if tall else stop
    return out


def has_tall(piece: str) -> bool:
    return "k" in piece.replace("ckh", "")


def read_quarters(written: list[str], front: tuple = FRONT, back: tuple = BACK, stop: int = 0) -> list[tuple[int, int, int]]:
    out = []
    for word in written:
        tall = next((c for c in word if c in "tpf"), "")
        i, j, n = grid(front, back)[word.replace(tall, "k", 1) if tall else word]
        out.append(((i - STOPS[stop]) % SIZE, (j - STOPS[stop]) % SIZE, n))
        if has_tall(front[i]):
            stop = TALL.index(tall or "k")
    return out


def line_marks(words: list[list[int]], front: tuple = FRONT, back: tuple = BACK, start: int = 0, line: int = LINE) -> list[tuple]:
    out = []
    for i, (a, b, n) in enumerate(pairs(words), start):
        stop = i // line % PARAGRAPH % len(CYCLE)
        mark = CYCLE[stop] if i % line == 0 else ""
        out.append((mark + front[(a + stop) % SIZE] + "e" * n + back[(b + stop) % SIZE], 1 if n == 3 else 2, a, b, n, stop, mark))
    return out


def read_line_marks(written: list[str], front: tuple = FRONT, back: tuple = BACK, start: int = 0, line: int = LINE) -> list[tuple[int, int, int]]:
    out = []
    for i, word in enumerate(written, start):
        stop = i // line % PARAGRAPH % len(CYCLE)
        first, second, n = grid(front, back)[word[1:] if i % line == 0 else word]
        out.append(((first - stop) % SIZE, (second - stop) % SIZE, n))
    return out


def counting(words: list[list[int]], front: tuple = FRONT, back: tuple = BACK, start: int = 0, line: int = LINE, last: int = SIZE - 1) -> list[tuple]:
    out = []
    for i, (a, b, n) in enumerate(pairs(words), start):
        last = SIZE - 1 if i % line == 0 else last
        first = (last + a + 1) % SIZE
        second = (first + b + 1) % SIZE
        out.append((front[first] + "e" * n + back[second], 1 if n == 3 else 2, a, b, n, last, first, second))
        last = second
    return out


def read_counting(written: list[str], front: tuple = FRONT, back: tuple = BACK, start: int = 0, line: int = LINE, last: int = SIZE - 1) -> list[tuple[int, int, int]]:
    out = []
    for i, word in enumerate(written, start):
        last = SIZE - 1 if i % line == 0 else last
        first, second, n = grid(front, back)[word]
        out.append(((first - last - 1) % SIZE, (second - first - 1) % SIZE, n))
        last = second
    return out


def headwords(words: list[list[int]], book: dict[tuple, str], front: tuple = FRONT, back: tuple = BACK) -> list[tuple]:
    """
    A word of the input that stands in the column of headwords is written as its whole word; the words between
    two such are spelled by the table.
    """
    out, spelled = [], []
    for word in words + [None]:
        if word is not None and tuple(word) not in book:
            spelled.append(word)
            continue
        out += [step + ("",) for step in table(spelled, front, back)]
        spelled = []
        if word is not None:
            out.append((book[tuple(word)], len(word), -1, -1, 0, word))
    return out


def read_headwords(written: list[str], book: dict[tuple, str], front: tuple = FRONT, back: tuple = BACK) -> list[list[int]]:
    whole = {v: list(k) for k, v in book.items()}
    out, steps = [], []
    for word in written + [None]:
        if word is not None and word not in whole:
            steps.append(grid(front, back)[word])
            continue
        out += unpairs(steps)
        steps = []
        if word is not None:
            out.append(whole[word])
    return out


if __name__ == "__main__":
    main()
