"""
Machines in which one written word is one word of the text. (RemoteFox, 3 Oct 2026)

Step 1, does "a written word is a word of the text" fit the manuscript at all:
- (a) the length of the word in glyphs and in pieces. A piece is one setting of the two discs of
  scripts/slot_rings.py (front piece + count of e + back piece); every word is cut into the fewest pieces. Next
  to it the syllables in the words of real texts and the same texts written with the discs, a word for a word,
- (b) are the words that stand once two common words without a space more often than random strings of the
  same length made of the same pieces,
- (c) the curve of word frequencies of the manuscript against the words and against the syllables of real texts,
- (d) are the labels made of more pieces than the words of the paragraph text.
Every measure has a control where it should show nothing and one with a planted signal.

Step 2 and 3, eight machines that write one word for a word of the text; they differ in how the word is put
together and how the order of speech is hidden:
- W1: the settings of the syllables written one after another without a space,
- W2: the same, both discs turned after every word by the pieces just written,
- W3: W1 written through a turning grille of 6 x 6 windows, a whole word in a window,
- W4: only the first and the last syllable of the word (the scribe's abbreviation),
- W5: the 272 commonest words have a setting without e of their own, the others are spelled by syllables with e,
- W6: W1 with the syllables of a word in the order of their front pieces round the disc,
- W7: the list of W5 and the other words abbreviated as in W4,
- W8: W7 through the grille, and the seam put on when the square is copied into lines.
Measured as the family of scripts/cipher_family.py and with the measures of step 1. A written word counts as
attested when it stands in the paragraph text of hands 2 and 3 as transcribed (cipher_family compares with the
text with free variants merged, where sh never occurs).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_words.py [measure] [examples] [machines] [summary] [figures]
"""

from __future__ import annotations

import sys
import json
import math
import random
import textwrap
import functools
import statistics
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from facts import Context
from core_gain import gain
from core_gain import cores
from lm_gain import read_text
from collections import Counter
from label_pages import read
from slot_rings import cut
from slot_rings import three
from slot_rings import settings
from dataclasses import dataclass
from figure_parts import svg
from figure_parts import INK
from figure_parts import text
from figure_parts import BLUE
from figure_parts import MARK
from figure_parts import PALE
from figure_parts import RUST
from figure_parts import SOFT
from figure_parts import WOOD
from figure_parts import GREEN
from figure_parts import arrow
from figure_parts import polar
from figure_parts import table
from figure_parts import wheel
from multiprocessing import Pool
from cipher_family import LINE
from cipher_family import SHEET
from cipher_family import onset
from cipher_family import OUTPUT
from cipher_family import traces
from cipher_family import VOWELS
from cipher_family import ranking
from cipher_family import PARAGRAPH
from machines_grille import latin
from machines_grille import lined
from machines_grille import paged
from machines_grille import grille
from machines_grille import filling
from machines_grille import through
from machines_grille import positions
from machines_grille import seam_bits
from machines_grille import with_seam
from machines_grille import back_through
from machines_grille import without_seam
from syllable_id import syllabify
from lines import voynich_paragraphs

STORE = Path("machines_words")
PICTURES = Path("../images/stroje")
MACHINES = ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8")
LISTED = ("W5", "W7", "W8")
SHORTENED = ("W4", "W7", "W8")
GRILLED = ("W3", "W8")
GROUPS = ("latin", "italian", "oldczech", "mhg")
NAMED = ("latin", "italian", "oldczech", "mhg")
REFERENCE = "latin_herbarium_egerton747"
PHRASE = "aqua vitae bis in die"
LONG = "aqua vitae bis in die recipe radicem et folia salviae et coque in vino albo usque"
GAIN = "word-bigram gain (bits)"
KEPT = ("positional rigidity", "word length spread", "hapax share", "top-10 word coverage", "frequent words in bursts", "ending climate (mbit)")
N = 17
COMMON = 5
SHUFFLES = 5
SHEETS = (5, 12)


@dataclass
class Tables:
    heads: dict[str, int]
    rests: dict[str, int]
    signs: dict[str, int]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    chosen = sys.argv[1:] or ["measure", "examples", "machines", "summary"]
    if "measure" in chosen:
        measure()
    if "supplement" in chosen:
        supplement()
    if "examples" in chosen:
        examples()
    if "machines" in chosen:
        machines()
    if "summary" in chosen:
        summary()
    if "figures" in chosen:
        figures()


@functools.lru_cache
def discs() -> tuple[tuple[str, ...], tuple[str, ...]]:
    front, back = settings()
    return tuple(front), tuple(back)


@functools.lru_cache
def signs() -> tuple[tuple[int, int], ...]:
    """
    The cells of the list of common words: every row is a place of the back disc, every column a front piece
    that is not empty; the commonest word stands in the first cell of the first row.
    """
    front, _ = discs()
    return tuple((a, b) for b in range(N) for a in range(N) if front[a])


@functools.lru_cache
def units(wide: bool = False, counts: tuple[str, ...] = ("", "e", "ee")) -> dict[str, int]:
    """
    Every word one setting can write, with the number of settings that write it. With wide, the discs carry
    every piece that makes more than half a percent of the words of hands 1, 2 and 3 and the counter goes to eee.
    """
    front, back = discs()
    if wide:
        words = [three(w) for w in map(cut, manuscript("123", merged=False)) if w]
        front, back = ([v for v, n in Counter(w[k] for w in words).items() if n >= 0.005 * len(words)] for k in (0, 2))
        counts = ("", "e", "ee", "eee")
    return dict(Counter(f + e + b for f in front for e in counts for b in back if f + e + b))


def fewest(word: str, stock: dict[str, int]) -> list[str] | None:
    """
    The word cut into the fewest pieces of the stock, or None when it cannot be cut.
    """
    best: list[list[str] | None] = [None] * (len(word) + 1)
    best[0] = []
    for i in range(len(word)):
        if best[i] is None:
            continue
        for j in range(i + 1, min(len(word), i + 12) + 1):
            if word[i:j] in stock and (best[j] is None or len(best[j]) > len(best[i]) + 1):
                best[j] = best[i] + [word[i:j]]
    return best[len(word)]


def ways(word: str, stock: dict[str, int], most: int) -> int:
    """
    In how many ways the word can be read as a row of at most `most` settings of the stock.
    """
    reach = [[0] * (most + 1) for _ in range(len(word) + 1)]
    reach[0][0] = 1
    for i in range(len(word)):
        for k in range(most):
            if not reach[i][k]:
                continue
            for j in range(i + 1, min(len(word), i + 12) + 1):
                if word[i:j] in stock:
                    reach[j][k + 1] += reach[i][k] * stock[word[i:j]]
    return sum(reach[len(word)])


@functools.lru_cache
def manuscript(hands: str = "23", merged: bool = True, kind: str = "P") -> tuple:
    """
    The words of the manuscript as transcribed: the paragraph text (or the labels) of the given hands, as
    strings, or as tuples of glyphs when merged is False.
    """
    words = [w for page in read().values() if page.hand in hands for line in page.lines if line.kind.startswith(kind) for w in line.words]
    return tuple("".join(w) for w in words) if merged else tuple(words)


def glyphs(word: str) -> int:
    return len(GLYPHS.findall(word))


def lengths(words: list[str]) -> Counter:
    return Counter(min(glyphs(w), 12) for w in words)


def distance(a: Counter, b: Counter) -> float:
    """
    The share of the words that would have to change their length to turn one spread of lengths into the other.
    """
    return sum(abs(a[k] / sum(a.values()) - b[k] / sum(b.values())) for k in set(a) | set(b)) / 2


def pieces(words: list[str], stock: dict[str, int]) -> tuple[list[float], float]:
    """
    The share of the words made of one, two, three and more pieces, the share that cannot be cut, and the mean
    number of pieces of those that can.
    """
    cuts = {w: fewest(w, stock) for w in set(words)}
    sizes = [len(cuts[w]) if cuts[w] else 0 for w in words]
    seen = Counter(min(s, 4) for s in sizes)
    return [seen[k] / len(words) for k in (1, 2, 3, 4, 0)], statistics.mean(s for s in sizes if s)


def shape(words: list[str]) -> dict:
    sizes = [glyphs(w) for w in words]
    seen = Counter(words)
    share, mean = pieces(words, units())
    return {
        "length": statistics.mean(sizes),
        "spread": statistics.pstdev(sizes),
        "to manuscript": distance(lengths(words), lengths(list(manuscript()))),
        "pieces": share,
        "pieces mean": mean,
        "no e": sum("e" not in w for w in words) / len(words),
        "top 10": sum(n for _, n in seen.most_common(10)) / len(words),
        "kinds": len(seen),
        "once": sum(n == 1 for n in seen.values()) / len(seen),
    }


def groups() -> dict[str, str]:
    found = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            found.setdefault(path.stem.split("_")[0], path.stem)
    return {group: name for group, name in found.items() if latin(name)}


def largest(group: str) -> str:
    return max(Path("period").glob(f"{group}_*.txt"), key=lambda path: path.stat().st_size).stem


def chosen_texts() -> list[str]:
    found = groups()
    return [found.get(group) or largest(group) for group in GROUPS]


def tables_for(code: str, plain: list[str]) -> Tables:
    """
    The tables a scribe would draw up for his text: the commonest words on the list, the commonest onsets and
    rests of the syllables that are spelled on the fixed ring.
    """
    listed = {}
    if code in LISTED:
        listed = {word: rank for rank, (word, _) in enumerate(Counter(plain).most_common(len(signs())))}
    parts = [onset(part) for word in plain if word not in listed for part in spelled(code, word)]
    return Tables(ranking([head for head, _ in parts]), ranking([rest for _, rest in parts]), listed)


def spelled(code: str, word: str) -> list[str]:
    parts = syllabify(word, VOWELS)
    return [parts[0], parts[-1]] if code in SHORTENED and len(parts) > 2 else parts


def write(code: str, plain: list[str], tables: Tables, keys: list[int]) -> tuple[list[str], list[list[tuple]]]:
    """
    The written words and, for every word, the steps that made it: the syllable (or the listed word), the place
    of its onset and of its rest on the fixed ring, and the front piece, the count of e and the back piece read.
    """
    front, back = discs()
    counts = (1, 2) if code in LISTED else (0, 1, 2)
    out, log, turn = [], [], (0, 0)
    for i, word in enumerate(plain):
        key = keys[i // SHEET]
        if word in tables.signs:
            a, b = signs()[tables.signs[word]]
            steps = [(word, None, b, a, 0, (b + key) % N)]
        else:
            steps = []
            for part in spelled(code, word):
                head, rest = onset(part)
                h = tables.heads.get(head, len(tables.heads)) % N
                place = tables.rests.get(rest, len(tables.rests)) % (len(counts) * N)
                a, b, count = (h + turn[0]) % N, (place + turn[1] + key) % N, counts[place // N]
                if not front[a] and not count and not back[b]:
                    b = (b + 1) % N
                steps.append((part, h, place, a, count, b))
        if code == "W6":
            steps.sort(key=lambda step: step[3])
        if code == "W2":
            turn = (steps[-1][5], steps[-1][3])
        log.append(steps)
        out.append("".join(front[a] + "e" * count + back[b] for *_, a, count, b in steps))
    return out, log


def stock_of(code: str) -> tuple[dict[str, int], int]:
    return (units(counts=("e", "ee")) if code in LISTED else units()), (2 if code in SHORTENED else 12)


def readable(code: str, words: list[str]) -> float:
    """
    The share of the written words that can be cut into settings in one way only. In the machines with a list a
    word without e is one listed word and a word with e is spelled.
    """
    front, back = discs()
    listed = Counter(f + b for f in front for b in back if f)
    stock, most = stock_of(code)
    count = {}
    for word in set(words):
        count[word] = ways(word, stock, most) + (listed[word] if code in LISTED else 0)
    return sum(count[w] == 1 for w in words) / len(words)


def covered(code: str, plain: list[str], tables: Tables) -> float:
    """
    The share of the words of the text whose every written part has a place of its own on the list or the ring.
    """
    rings = 2 if code in LISTED else 3
    own = lambda part: tables.heads.get(onset(part)[0], N) < N and tables.rests.get(onset(part)[1], rings * N) < rings * N
    return sum(word in tables.signs or all(own(part) for part in spelled(code, word)) for word in plain) / len(plain)


def run(job: tuple[str, str]) -> dict:
    name, code = job
    plain = [w for w in read_text(name) if w][:OUTPUT]
    rng = random.Random(name + code)
    tables = tables_for(code, plain)
    written, _ = write(code, plain, tables, [rng.randrange(N) for _ in range(len(plain) // SHEET + 1)])
    row = {"name": name, "machine": code, "readable": readable(code, written), "covered": covered(code, plain, tables)}
    row["syllables left"] = sum(len(spelled(code, w)) for w in plain) / sum(len(syllabify(w, VOWELS)) for w in plain)
    used = sum(len(w) for w in plain)
    if code in GRILLED:
        order = filling("square", 6, 6, grille("square", 6, 6, rng, apart=True))
        numbers = through(list(range(len(written))), order)
        row["neighbours kept"] = sum(abs(a - b) == 1 for a, b in zip(numbers, numbers[1:])) / (len(numbers) - 1)
        written, used = [written[k] for k in numbers], sum(len(plain[k]) for k in numbers)
    row["seam bare"] = seam_bits(lined(written))
    if code == "W8":
        layered = with_seam(written)
        row["seam off"] = sum(a == b for a, b in zip(without_seam(layered), written)) / len(written)
        written = layered
    row.update(sieve(written))
    row["length"] = sum(glyphs(w) for w in written) / used
    return row


def sieve(written: list[str]) -> dict:
    paragraphs = paged(written)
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
    seam, spot, head = traces(paragraphs)
    known = set(manuscript())
    row = {"facts": len(FACTS) - len(failed), "failed": failed, "word gain": values[GAIN], "core gain": gain(cores(paragraphs))}
    row.update({"ending core": seam, "place ending": spot, "four": head, "found": sum(w in known for w in written) / len(written)})
    row.update({"seam": seam_bits(lined(written)), "shape": shape(written), "values": {k: values[k] for k in KEPT}})
    return row


def machines() -> None:
    chosen = [m for m in MACHINES if m in sys.argv[1:]] or MACHINES
    names = chosen_texts()
    path = STORE / "runs.jsonl"
    done = {(r["name"], r["machine"]) for r in rows_of(path)}
    jobs = [(name, code) for code in chosen for name in names if (name, code) not in done]
    with Pool(2) as pool, path.open("a") as store:
        for row in pool.imap_unordered(run, jobs):
            store.write(json.dumps(row) + "\n")
            store.flush()


def rows_of(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def summary() -> None:
    rows = rows_of(STORE / "runs.jsonl")
    ours = shape(list(manuscript())[:OUTPUT])
    print(f"\n  the manuscript, paragraph text of hands 2 and 3, first {OUTPUT} words: {show(ours)}; seam {manuscript_seam():.3f}")
    for code in MACHINES:
        mine = [r for r in rows if r["machine"] == code]
        if not mine:
            continue
        med = lambda key: statistics.median(r[key] for r in mine)
        form = lambda key: statistics.median(r["shape"][key] for r in mine)
        often = Counter(f for r in mine for f in r["failed"])
        print(f"\n  {code}: {len(mine)} texts ({', '.join(r['name'].split('_')[0] for r in mine)})", flush=True)
        print(f"     facts passed of {len(FACTS)}: median {med('facts')}, best {max(r['facts'] for r in mine)}; fails in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")
        print(f"     word gain: median {med('word gain'):.3f}, lowest {min(r['word gain'] for r in mine):.3f}; core gain: median {med('core gain'):.3f}")
        print(f"     ending -> next core: median {med('ending core'):.3f}; place in line -> ending: median {med('place ending'):.3f}; four commonest cores: median {med('four'):.0%}")
        print(f"     written words found in the manuscript: median {med('found'):.0%}; glyphs per letter of the input: median {med('length'):.2f}; syllables of the text that are written: {med('syllables left'):.0%}")
        print(f"     different words in {OUTPUT}: median {form('kinds'):.0f} ({min(r['shape']['kinds'] for r in mine)} .. {max(r['shape']['kinds'] for r in mine)}); standing once: median {form('once'):.0%}; ten commonest words: {form('top 10'):.0%}; words without e: {form('no e'):.0%}")
        print(f"     glyphs in a word: mean {form('length'):.2f}, spread {form('spread'):.2f}; words that would have to change length: {form('to manuscript'):.0%}")
        share = [statistics.median(r["shape"]["pieces"][k] for r in mine) for k in range(5)]
        print(f"     words of 1, 2, 3, more pieces: {share[0]:.0%}, {share[1]:.0%}, {share[2]:.0%}, {share[3]:.0%}; cannot be cut {share[4]:.0%}; mean {form('pieces mean'):.2f}")
        print(f"     seam, last glyph -> first glyph of the next word: median {med('seam'):.3f} (before the seam layer {med('seam bare'):.3f})")
        print(f"     words cut into settings in one way only: median {med('readable'):.0%}; words of the text with a place of their own on the tables: median {med('covered'):.0%}")
        print("     " + "; ".join(f"{k}: {statistics.median(r['values'][k] for r in mine):.2f}" for k in KEPT))
        if code in GRILLED:
            print(f"     neighbours of the text that stay neighbours in the writing: median {med('neighbours kept'):.1%}")
        if code == "W8":
            print(f"     words read right when the seam layer is taken off again: median {med('seam off'):.1%}")


def show(form: dict) -> str:
    share = form["pieces"]
    return f"glyphs in a word mean {form['length']:.2f}, spread {form['spread']:.2f}; pieces 1, 2, 3, more: {share[0]:.0%}, {share[1]:.0%}, {share[2]:.0%}, {share[3]:.0%}, cannot be cut {share[4]:.0%}, mean {form['pieces mean']:.2f}; without e {form['no e']:.0%}; ten commonest words {form['top 10']:.0%}; different words {form['kinds']}, once {form['once']:.0%}"


def manuscript_seam() -> float:
    lines = [line.words for page in read().values() if page.hand in "23" for line in page.lines if line.kind.startswith("P") and line.words]
    return seam_bits(lines)


def measure() -> None:
    rng = random.Random(1)
    found = groups()
    texts = {name: [w for w in read_text(name) if w][:OUTPUT] for name in found.values()}
    texts = {name: plain for name, plain in texts.items() if len(plain) == OUTPUT}
    written = {}
    for name, plain in texts.items():
        keys = [random.Random(name).randrange(N) for _ in range(OUTPUT // SHEET + 1)]
        written[name] = write("W1", plain, tables_for("W1", plain), keys)[0]
    named = {group: found[group] for group in NAMED if found.get(group) in texts}
    print(f"  step 1: {len(texts)} texts in Latin script, {OUTPUT} words of each; named: {', '.join(f'{g} = {n}' for g, n in named.items())}")
    length_of_word(texts, written, named, rng)
    glued(texts, written, named, rng)
    curve(texts, named, rng)
    labels(rng)
    supplement()


def by_pieces(words: list[str]) -> str:
    """
    The mean number of glyphs of the words made of one, two and three pieces.
    """
    sizes = {w: len(fewest(w, units()) or []) for w in set(words)}
    return ", ".join(f"{k} pieces {statistics.mean(glyphs(w) for w in words if sizes[w] == k):.2f}" for k in (1, 2, 3))


def supplement() -> None:
    rng = random.Random(2)
    ours = list(manuscript())[:OUTPUT]
    name = largest("oldczech")
    plain = [w for w in read_text(name) if w][:OUTPUT]
    written = write("W1", plain, tables_for("W1", plain), [random.Random(name).randrange(N) for _ in range(OUTPUT // SHEET + 1)])[0]
    print("\n  supplement")
    print(f"     glyphs in a word by the number of pieces, manuscript hands 2 and 3: {by_pieces(ours)}")
    print(f"     glyphs in a word by the number of pieces, hand 1: {by_pieces(list(manuscript('1')))}")
    for group in NAMED:
        text_ = plain if group == "oldczech" else [w for w in read_text(groups()[group]) if w][:OUTPUT]
        made = written if group == "oldczech" else write("W1", text_, tables_for("W1", text_), [5] * (OUTPUT // SHEET + 1))[0]
        print(f"     glyphs in a word by the number of pieces, {group} written a word for a word: {by_pieces(made)}")
    sizes = Counter(min(len(syllabify(w, VOWELS)), 4) for w in plain)
    print(f"     oldczech (the largest text of the group, {len(plain)} words; no file of the group is above 400 kB): syllables in a word 1, 2, 3, more: " + ", ".join(f"{sizes[k] / len(plain):.0%}" for k in (1, 2, 3, 4)) + f", mean {statistics.mean(len(syllabify(w, VOWELS)) for w in plain):.2f}; letters in a word mean {statistics.mean(map(len, plain)):.2f}, spread {statistics.pstdev(map(len, plain)):.2f}")
    form = shape(written)
    print(f"        written a word for a word: {show(form)}; words that would have to change length {form['to manuscript']:.0%}")
    cutter = lambda w: fewest(w, units())
    print(f"     oldczech, written a word for a word: {told(halves(written, rng, cutter))}")
    print(f"     oldczech, the text itself (pieces are syllables): {told(halves(plain, rng, lambda w: syllabify(w, VOWELS)))}")
    row_of = lambda row: f"slope {row[0]:.2f}, ten commonest {row[1]:.0%}, once {row[2]:.0%}, different {row[3]}"
    print(f"     oldczech: words {row_of(zipf(plain))}; syllables {row_of(zipf([part for w in plain for part in syllabify(w, VOWELS)][:OUTPUT]))}")
    seen = Counter(ours)
    common = {w for w, n in seen.items() if n >= COMMON}
    pairs = [(a, b) for a, b in zip(ours, ours[1:])]
    print(f"     what a glued pair would give, manuscript hands 2 and 3: of the pairs of neighbours {sum(a in common and b in common for a, b in pairs) / len(pairs):.1%} are two common words; {sum(seen[a + b] > 0 for a, b in pairs) / len(pairs):.1%} of the pairs written together are a word of the text, {sum(seen[a + b] == 1 for a, b in pairs) / len(pairs):.1%} a word that stands once")
    mixed = ours[:]
    rng.shuffle(mixed)
    print(f"        the same with the words in random order: {sum(seen[a + b] > 0 for a, b in zip(mixed, mixed[1:])) / len(pairs):.1%} a word of the text, {sum(seen[a + b] == 1 for a, b in zip(mixed, mixed[1:])) / len(pairs):.1%} a word that stands once")


def length_of_word(texts: dict, written: dict, named: dict, rng: random.Random) -> None:
    print("\n  (a) the length of the word, in glyphs and in pieces (a piece is one setting of two discs of 17 and a counter of e)")
    for hands in ("1", "2", "3", "23"):
        words = list(manuscript(hands))
        seen = lengths(words)
        print(f"     hand {hands}: {len(words)} words; {show(shape(words))}")
        print("        share of the words by glyphs 1..12: " + " ".join(f"{seen[k] / len(words):.0%}" for k in range(1, 13)))
        share, mean = pieces(words, units(wide=True))
        print(f"        with the wide discs ({len(units(wide=True))} words of one setting): pieces 1, 2, 3, more: {share[0]:.0%}, {share[1]:.0%}, {share[2]:.0%}, {share[3]:.0%}, cannot be cut {share[4]:.0%}, mean {mean:.2f}")
    words = list(manuscript())
    single = [w for w in words if len(fewest(w, units()) or []) == 1]
    mixed = ["".join(rng.sample(GLYPHS.findall(w), glyphs(w))) for w in words]
    pairs = [a + b for a, b in zip(rng.sample(single, 3000), rng.sample(single, 3000))]
    share, mean = pieces(mixed, units())
    print(f"     control, the glyphs of every word of hands 2 and 3 shuffled: pieces 1, 2, 3, more: {share[0]:.0%}, {share[1]:.0%}, {share[2]:.0%}, {share[3]:.0%}, cannot be cut {share[4]:.0%}, mean {mean:.2f}")
    share, mean = pieces(pairs, units())
    print(f"     planted, 3000 pairs of one-piece words glued: pieces 1, 2, 3, more: {share[0]:.0%}, {share[1]:.0%}, {share[2]:.0%}, {share[3]:.0%}, cannot be cut {share[4]:.0%}, mean {mean:.2f}")
    rows = {}
    for name, plain in texts.items():
        sizes = Counter(min(len(syllabify(w, VOWELS)), 4) for w in plain)
        rows[name] = {"syllables": [sizes[k] / len(plain) for k in (1, 2, 3, 4)], "syllables mean": statistics.mean(len(syllabify(w, VOWELS)) for w in plain), "letters": statistics.mean(map(len, plain)), "letters spread": statistics.pstdev(map(len, plain)), **shape(written[name])}
    for group, name in named.items():
        row = rows[name]
        print(f"     {group}: syllables in a word 1, 2, 3, more: " + ", ".join(f"{v:.0%}" for v in row["syllables"]) + f", mean {row['syllables mean']:.2f}; letters in a word mean {row['letters']:.2f}, spread {row['letters spread']:.2f}")
        print(f"        written a word for a word: {show(row)}; words that would have to change length {row['to manuscript']:.0%}")
    med = lambda key: statistics.median(row[key] for row in rows.values())
    part = lambda key, k: statistics.median(row[key][k] for row in rows.values())
    print(f"     median of {len(rows)} texts: syllables in a word 1, 2, 3, more: " + ", ".join(f"{part('syllables', k):.0%}" for k in range(4)) + f", mean {med('syllables mean'):.2f} ({min(r['syllables mean'] for r in rows.values()):.2f} .. {max(r['syllables mean'] for r in rows.values()):.2f})")
    print(f"        written a word for a word: glyphs in a word mean {med('length'):.2f}, spread {med('spread'):.2f} (lowest {min(r['spread'] for r in rows.values()):.2f}); pieces 1, 2, 3, more: " + ", ".join(f"{part('pieces', k):.0%}" for k in range(4)) + f", mean {med('pieces mean'):.2f}; words that would have to change length {med('to manuscript'):.0%} (lowest {min(r['to manuscript'] for r in rows.values()):.0%})")
    ours = shape(list(manuscript())[:OUTPUT])
    print(f"        texts with the spread of glyphs at most that of the manuscript ({ours['spread']:.2f}): {sum(r['spread'] <= ours['spread'] for r in rows.values())} of {len(rows)}; with at least as many one-piece words ({ours['pieces'][0]:.0%}): {sum(r['pieces'][0] >= ours['pieces'][0] for r in rows.values())}")
    (STORE / "lengths.json").write_text(json.dumps({"manuscript": ours, "texts": rows}, indent=1))


def halves(words: list[str], rng: random.Random, cutter, floor: int = COMMON) -> dict:
    """
    Of the words that stand once, the share that is two common words without a space, next to random strings
    of the same length and the same number of pieces drawn from the pieces of those words (the first piece from
    the first pieces, the others from the others).
    """
    seen = Counter(words)
    common = {w for w, n in seen.items() if n >= floor}
    two = lambda w: any(w[:i] in common and w[i:] in common for i in range(1, len(w)))
    once = [(w, cutter(w)) for w, n in seen.items() if n == 1]
    cuts = [(w, parts) for w, parts in once if parts]
    heads = [parts[0] for _, parts in cuts]
    tails = [part for _, parts in cuts for part in parts[1:]]
    made = []
    for _ in range(SHUFFLES):
        for w, parts in cuts:
            for _ in range(200):
                other = "".join([rng.choice(heads)] + [rng.choice(tails) for _ in parts[1:]])
                if len(other) == len(w) and other != w:
                    made.append(other)
                    break
    return {
        "once": len(once),
        "cut": len(cuts),
        "real": sum(two(w) for w, _ in cuts) / max(len(cuts), 1),
        "random": sum(map(two, made)) / max(len(made), 1),
        "common": len(common),
    }


def told(row: dict) -> str:
    return f"{row['once']} words stand once, {row['cut']} can be cut; two common words (of {row['common']}) without a space: {row['real']:.1%}, random strings {row['random']:.1%}, ratio {row['real'] / max(row['random'], 1e-9):.2f}"


def paste(words: list[str], rng: random.Random, share: float = 0.05) -> list[str]:
    out, skip = [], False
    for a, b in zip(words, words[1:] + [""]):
        if skip:
            skip = False
            continue
        if b and rng.random() < share:
            out.append(a + b)
            skip = True
        else:
            out.append(a)
    return out


def glued(texts: dict, written: dict, named: dict, rng: random.Random) -> None:
    print(f"\n  (b) are the words that stand once two common words without a space? (common: at least {COMMON} times in the {OUTPUT} words)")
    by_pieces = lambda w: fewest(w, units())
    ours = list(manuscript())[:OUTPUT]
    print(f"     manuscript, hands 2 and 3: {told(halves(ours, rng, by_pieces))}")
    print(f"     manuscript, hand 1: {told(halves(list(manuscript('1')), rng, by_pieces))}")
    mixed = ours[:]
    rng.shuffle(mixed)
    print(f"     control, the same words in random order (must not change): {told(halves(mixed, rng, by_pieces))}")
    print(f"     planted, one pair of neighbours in twenty glued: {told(halves(paste(ours, rng), rng, by_pieces))}")
    rows, plain_rows = {}, {}
    for name, plain in texts.items():
        rows[name] = halves(written[name], rng, by_pieces)
        plain_rows[name] = halves(plain, rng, lambda w: syllabify(w, VOWELS))
    for group, name in named.items():
        print(f"     {group}, written a word for a word: {told(rows[name])}")
        print(f"     {group}, the text itself (pieces are syllables): {told(plain_rows[name])}")
    for title, table_ in (("written a word for a word", rows), ("the texts themselves", plain_rows)):
        ratio = sorted(r["real"] / max(r["random"], 1e-9) for r in table_.values())
        print(f"     median of {len(table_)} texts, {title}: two common words {statistics.median(r['real'] for r in table_.values()):.1%}, random strings {statistics.median(r['random'] for r in table_.values()):.1%}, ratio median {statistics.median(ratio):.2f} ({ratio[0]:.2f} .. {ratio[-1]:.2f})")
    name = named.get("latin") or next(iter(texts))
    print(f"     planted in {name} written a word for a word, one pair in twenty glued: {told(halves(paste(written[name], rng), rng, by_pieces))}")
    (STORE / "glued.json").write_text(json.dumps({"written": rows, "plain": plain_rows}, indent=1))


def zipf(tokens: list) -> tuple[float, float, float, int]:
    """
    The slope of the frequency against the rank (both in logarithms, the 300 commonest), the share of the ten
    commonest, the share of the different words that stand once, and the number of different words.
    """
    counts = sorted(Counter(tokens).values(), reverse=True)
    points = [(math.log(rank + 1), math.log(n)) for rank, n in enumerate(counts[:300])]
    mx, my = statistics.mean(x for x, _ in points), statistics.mean(y for _, y in points)
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return slope, sum(counts[:10]) / len(tokens), sum(n == 1 for n in counts) / len(counts), len(counts)


def curve(texts: dict, named: dict, rng: random.Random) -> None:
    print(f"\n  (c) the curve of frequencies: slope over the 300 commonest, share of the ten commonest, share standing once, different words (in {OUTPUT})")
    row_of = lambda row: f"slope {row[0]:.2f}, ten commonest {row[1]:.0%}, once {row[2]:.0%}, different {row[3]}"
    ours = zipf(["".join(w) for p in voynich_paragraphs("B") for row in p for w in row][:OUTPUT])
    print(f"     Voynich B (free variants merged): {row_of(ours)}")
    print(f"     Voynich A (11 231 words): {row_of(zipf([''.join(w) for p in voynich_paragraphs('A') for row in p for w in row]))}")
    print(f"     hands 2 and 3 as transcribed: {row_of(zipf(list(manuscript())[:OUTPUT]))}")
    even = [rng.randrange(3000) for _ in range(OUTPUT)]
    weights = [1 / (rank + 1) for rank in range(5000)]
    print(f"     control, 3000 words all equally common: {row_of(zipf(even))}")
    print(f"     planted, 5000 words with frequency 1 / rank: {row_of(zipf(rng.choices(range(5000), weights, k=OUTPUT)))}")
    words = {name: zipf(plain) for name, plain in texts.items()}
    parts = {name: zipf([part for w in plain for part in syllabify(w, VOWELS)][:OUTPUT]) for name, plain in texts.items()}
    for group, name in named.items():
        print(f"     {group}: words {row_of(words[name])}; syllables {row_of(parts[name])}")
    for title, rows in (("words", words), ("syllables", parts)):
        print(f"     median of {len(rows)} texts, {title}: " + row_of(tuple(statistics.median(r[k] for r in rows.values()) for k in range(4))) + f"; slope {min(r[0] for r in rows.values()):.2f} .. {max(r[0] for r in rows.values()):.2f}, ten commonest {min(r[1] for r in rows.values()):.0%} .. {max(r[1] for r in rows.values()):.0%}, once {min(r[2] for r in rows.values()):.0%} .. {max(r[2] for r in rows.values()):.0%}")
    for k, title in enumerate(("slope", "ten commonest", "standing once", "different words")):
        print(f"     {title}: the words are nearer to the manuscript than the syllables in {sum(abs(words[n][k] - ours[k]) < abs(parts[n][k] - ours[k]) for n in texts)} of {len(texts)} texts")
    (STORE / "curve.json").write_text(json.dumps({"manuscript": ours, "words": words, "syllables": parts}, indent=1))


def labels(rng: random.Random) -> None:
    print("\n  (d) are the labels made of more pieces than the words of the paragraph text? (all hands)")
    hands = "".join(sorted({page.hand for page in read().values()}))
    names = list(manuscript(hands, kind="L"))
    body = list(manuscript(hands))
    seen = Counter(body)
    rare = [w for w, n in seen.items() if n == 1]

    def stat(words: list[str]) -> tuple[float, float, float, float]:
        sizes = [len(fewest(w, units()) or []) for w in words]
        return statistics.mean(s for s in sizes if s), sum(s != 1 for s in sizes) / len(words), statistics.mean(map(glyphs, words)), sum(s == 0 for s in sizes) / len(words)

    line = lambda row: f"pieces mean {row[0]:.2f}, not one piece {row[1]:.0%} (of that cannot be cut {row[3]:.0%}), glyphs mean {row[2]:.2f}"
    print(f"     labels: {len(names)} words, {len(set(names))} different; {line(stat(names))}")
    print(f"     labels, every different word once: {line(stat(sorted(set(names))))}")
    print(f"     paragraph text: {len(body)} words; {line(stat(body))}")
    print(f"     paragraph text, every different word once ({len(seen)}): {line(stat(sorted(seen)))}")
    print(f"     paragraph text, words that stand once ({len(rare)}): {line(stat(rare))}")
    fresh = sorted(set(names) - set(seen))
    print(f"     labels that never stand in the paragraph text ({len(fresh)}): {line(stat(fresh))}")
    draws = [stat(rng.sample(body, len(names)))[1] for _ in range(300)]
    print(f"     control, {len(names)} words drawn from the paragraph text, 300 times: not one piece {statistics.mean(draws):.0%}, highest {max(draws):.0%}; the labels have {stat(names)[1]:.0%}")
    kinds = [stat(rng.sample(sorted(seen), len(set(names))))[1] for _ in range(300)]
    print(f"     control, {len(set(names))} different words drawn from the different words of the text: not one piece {statistics.mean(kinds):.0%}, highest {max(kinds):.0%}; the different labels have {stat(sorted(set(names)))[1]:.0%}")
    planted = paste(rng.sample(body, len(names)), rng, 0.3)
    print(f"     planted, a sample of the text with three pairs in ten glued: {line(stat(planted))}")
    for section in sorted({page.section for page in read().values()}):
        mine = [("".join(w)) for page in read().values() if page.section == section for l in page.lines if l.kind.startswith("L") for w in l.words]
        text_ = [("".join(w)) for page in read().values() if page.section == section for l in page.lines if l.kind.startswith("P") for w in l.words]
        if len(mine) >= 40 and len(text_) >= 40:
            print(f"     section {section}: labels ({len(mine)}) {line(stat(mine))}; text ({len(text_)}) {line(stat(text_))}")


def sample(code: str, message: str, key: int, tables: Tables) -> tuple[list[str], list[list[tuple]]]:
    return write(code, message.lower().split(), tables, [key] * 9)


def spoken(code: str, word: str, steps: list[tuple], tables: Tables) -> str:
    return word if word in tables.signs else "-".join(step[0] for step in steps)


def reading(code: str, written: str, tables: Tables, key: int, turn: tuple[int, int] = (0, 0)) -> list[str]:
    """
    Every way the reader can take a written word: a listed word, or a row of syllables put together from the
    onset and the rest that stand at the pieces on the fixed ring.
    """
    front, back = discs()
    heads = {rank: head for head, rank in tables.heads.items() if rank < N}
    counts = (1, 2) if code in LISTED else (0, 1, 2)
    rests = {rank: rest for rest, rank in tables.rests.items() if rank < len(counts) * N}
    listed = {rank: word for word, rank in tables.signs.items()}
    most = stock_of(code)[1]
    out = []
    if code in LISTED:
        for rank, (a, b) in enumerate(signs()):
            if front[a] + back[(b + key) % N] == written and rank in listed:
                out.append(listed[rank])

    def walk(rest: str, done: list[str]) -> None:
        if not rest:
            out.append("-".join(done))
            return
        if len(done) == most:
            return
        for a in range(N):
            for n, count in enumerate(counts):
                for b in range(N):
                    piece = front[a] + "e" * count + back[b]
                    place = n * N + (b - key - turn[1]) % N
                    if piece and rest.startswith(piece) and (a - turn[0]) % N in heads and place in rests:
                        walk(rest[len(piece) :], done + [heads[(a - turn[0]) % N] + rests[place]])

    walk(written, [])
    return sorted(set(out))


def square(words: list[str], side: int, windows: list) -> tuple[list[str], list[list[tuple[int, int]]]]:
    order = filling("square", side, side, windows)
    return through(words, order), positions("square", side, side, windows)


def examples() -> None:
    """
    The word AQUA and two sentences through every machine, with the tables of the Latin herbal; saved for the
    figures and the document.
    """
    plain = [w for w in read_text(REFERENCE) if w][:OUTPUT]
    first, second = SHEETS
    made = {}
    print(f"\n  examples (tables from the first {OUTPUT} words of {REFERENCE}; the back disc at {first}, on another sheet at {second})")
    windows = grille("square", 4, 4, random.Random(4), apart=True)
    for code in MACHINES:
        tables = tables_for(code, plain)
        entry = {"listed": sorted(tables.signs, key=tables.signs.get)[:40]}
        print(f"\n     {code}")
        for title, message in (("aqua", "aqua"), ("phrase", PHRASE), ("long", LONG)):
            words, log = sample(code, message, first, tables)
            other, _ = sample(code, message, second, tables)
            turns = [(0, 0)] + [(steps[-1][5], steps[-1][3]) if code == "W2" else (0, 0) for steps in log[:-1]]
            back = [reading(code, w, tables, first, turn) for w, turn in zip(words, turns)]
            entry[title] = {"text": message.split(), "spoken": [spoken(code, w, s, tables) for w, s in zip(message.split(), log)], "written": words, "other": other, "back": back, "log": log, "turns": turns}
            print(f"        {message}")
            print(f"           said:     {' '.join(entry[title]['spoken'])}")
            print(f"           written:  {' '.join(words)}")
            print(f"           other:    {' '.join(other)}")
            print(f"           read back: {' | '.join('/'.join(ways_[:4]) + ('/…' if len(ways_) > 4 else '') for ways_ in back)}")
        for steps in entry["phrase"]["log"]:
            for part, h, place, a, count, b in steps:
                print(f"           {part:<8} front {a:2} e {count} back {b:2}   {discs()[0][a] or '∅'} + {'e' * count or '∅'} + {discs()[1][b] or '∅'}")
        if code in GRILLED:
            copied, laid = square(entry["long"]["written"], 4, windows)
            if code == "W8":
                copied = with_seam_rows(copied, 4)
            entry["square"] = {"windows": windows, "copied": copied, "said": through(entry["long"]["spoken"], filling("square", 4, 4, windows)), "positions": laid}
            assert back_through(through(entry["long"]["written"], filling("square", 4, 4, windows)), filling("square", 4, 4, windows)) == entry["long"]["written"]
            print(f"        through a grille of 4 x 4, windows at {windows}")
            for r in range(4):
                print("           " + " ".join(f"{w:<16}" for w in copied[4 * r : 4 * r + 4]))
        made[code] = entry
    (STORE / "examples.json").write_text(json.dumps(made, ensure_ascii=False, indent=1))


def with_seam_rows(flat: list[str], width: int) -> list[str]:
    """
    The seam layer of machines_grille on rows of the given width: a word that starts with k or t takes the
    beginning asked for by the last glyph of the word before it in the row.
    """
    from cipher_family import SEAM

    out = []
    for i, word in enumerate(flat):
        out.append((SEAM.get(out[-1][-1], "") if i % width and word[:1] in ("k", "t") else "") + word)
    return out


DRAWN = {
    "W1": ("slova_01_slabiky_za_sebou", "W1: slabiky jednoho slova psané za sebou", "Každá slabika slova dá jedno nastavení kotoučů. Nastavení jednoho slova se napíšou za sebou bez mezery, mezera přijde až za slovem.", ["Podložka (pevná): na okraji začátky slabik, pod nimi tři stopy zbytků slabik (bez e, jedno e, dvě e).", "Modrý kruh předních kusů stojí.", "Zelený kotouč zadních kusů se nastaví jednou za arch (tady o 5 políček)."], "Dva kruhy z pergamenu a podložka na dřevěném kolíčku. Jedna pohyblivá část.", "Na jiném archu se změní zadní kus každé slabiky. Dlouhé slovo textu dá dlouhé psané slovo."),
    "W2": ("slova_02_otoceni_po_slove", "W2: kotouče pootočené po každém slově", "Slovo se píše jako u W1. Když je dopsané, oba kruhy se pootočí podle jeho posledního nastavení, takže další slovo vyjde jinak.", ["Podložka (pevná): začátky slabik a tři stopy zbytků.", "Modrý kruh předních kusů a zelený kotouč zadních kusů se otáčejí oba.", "Po dopsaném slově otoč modrý kruh o tolik políček, kolik kusů stojí na zeleném kotouči před posledním napsaným zadním kusem, a zelený kotouč o tolik, kolik jich stojí na modrém kruhu před posledním napsaným předním kusem."], "Tři kruhy z pergamenu na jedné ose. Dvě pohyblivé části.", "Totéž slovo textu vyjde po každém předchozím slově jinak. Proto se slovník rozroste a skoro každé psané slovo stojí jen jednou."),
    "W3": ("slova_03_mrizka_slov", "W3: slova psaná okénky otočné mřížky", "Slova se skládají jako u W1, ale nepíšou se za sebou. Píšou se okénky mřížky, která se čtyřikrát otočí, a čtverec se pak opíše po řádcích.", ["Kotouč jako u W1, zelený kotouč zadních kusů nastavený jednou za arch.", "Mřížka: čtverec tuhého pergamenu, ve kterém je vyříznutá čtvrtina políček. Do okénka se napíše celé slovo.", "Po zaplnění okének se mřížka otočí o čtvrt kruhu. Po čtyřech polohách je čtverec plný. V měření má mřížka 6 × 6 políček, tady pro přehlednost 4 × 4."], "Kotouč a čtverec pergamenu s vyříznutými okénky. Dvě pohyblivé části (zelený kotouč a mřížka).", "Slova zůstanou stejná jako u W1, jen stojí jinde. Kdo má stejnou mřížku, přečte je v původním pořadí."),
    "W4": ("slova_04_zkratka_prvni_posledni", "W4: zkratka, první a poslední slabika", "Ze slova se napíše jen první a poslední slabika, jako písařská zkratka. Psané slovo má proto nejvýš dvě nastavení.", ["Kotouč jako u W1, zelený kotouč zadních kusů nastavený jednou za arch.", "Slovo o jedné nebo dvou slabikách se napíše celé. Z delšího se prostřední slabiky vynechají."], "Dva kruhy z pergamenu a podložka. Jedna pohyblivá část.", "Zpět to přečte jen ten, kdo jazyk zná a prostřední slabiky doplní. AQUA má dvě slabiky a napíše se celé; ze SALVIAE zbude sal a ae."),
    "W5": ("slova_05_seznam_a_hlaskovani", "W5: seznam častých slov a hláskování ostatních", "Častá slova mají na listu své políčko a napíšou se jedním nastavením bez e. Ostatní slova se hláskují po slabikách a každá slabika má e nebo ee.", ["List se seznamem: 16 sloupců (přední kusy), 17 řádků (místa zeleného kotouče), v políčkách 272 nejčastějších slov textu.", "Kotouč pro hláskování: podložka se začátky slabik a jen dvěma stopami zbytků (jedno e, dvě e).", "Zelený kotouč zadních kusů se nastaví jednou za arch; platí pro seznam i pro hláskování."], "List s tabulkou a kotouč ze dvou kruhů. Jedna pohyblivá část.", "Slovo bez e je slovo ze seznamu, slovo s e je hláskované. Na jiném archu se změní zadní kusy obojího."),
    "W6": ("slova_06_slabiky_podle_kotouce", "W6: slabiky v pořadí, jak jdou po kotouči", "Slovo se skládá jako u W1, ale jeho slabiky se napíšou v tom pořadí, v jakém stojí jejich přední kusy na modrém kruhu.", ["Kotouč jako u W1, zelený kotouč zadních kusů nastavený jednou za arch.", "Písař si nastavení všech slabik slova připraví a pak obejde modrý kruh jednou dokola od ukazatele; napíše je v pořadí, v jakém na ně narazí."], "Dva kruhy z pergamenu a podložka. Jedna pohyblivá část.", "Psané slovo má pevné pořadí kusů. Zpět se čte tak, že čtenář slabiky přerovná do slova, které zná."),
    "W7": ("slova_07_nomenklator_a_zkratka", "W7: nomenklátor na listu a zkratka zbytku", "Častá slova se píšou ze seznamu jedním nastavením bez e. Ostatní slova se zkrátí na první a poslední slabiku, obě s e.", ["List se seznamem (nomenklátor): 272 nejčastějších slov, sloupec je přední kus, řádek místo zeleného kotouče.", "Kotouč se dvěma stopami zbytků slabik (jedno e, dvě e) pro slova mimo seznam.", "Zelený kotouč se nastaví jednou za arch."], "List s tabulkou a kotouč ze dvou kruhů. Jedna pohyblivá část.", "Psané slovo má jedno nastavení (slovo ze seznamu) nebo nejvýš dvě (zkrácené slovo). Délka slov je proto v úzkém pásu."),
    "W8": ("slova_08_nomenklator_mrizka_sev", "W8: nomenklátor, zkratka, mřížka a šev při opisu", "Slova se skládají jako u W7, píšou se okénky otočné mřížky a při opisu čtverce do řádků dostane slovo na k nebo t začátek podle konce slova před sebou.", ["List se seznamem a kotouč jako u W7.", "Mřížka jako u W3 (v měření 6 × 6, tady 4 × 4).", "Šev je vrstva při opisu: po -y se před k a t píše qo, po -n, -l, -r, -s, -m se píše o. Na začátku řádku se nepíše nic."], "List s tabulkou, kotouč a mřížka. Dvě pohyblivé části (zelený kotouč a mřížka).", "Čtenář nejdřív sundá šev, pak položí mřížku a čte okénky; slovo bez e hledá v seznamu, slovo s e doplní z první a poslední slabiky."),
}


def wrapped(items: list[str], x: float, y: float, value: str, width: int = 70, size: int = 13, weight: str = "normal", fill: str = INK) -> float:
    for row in textwrap.wrap(value, width):
        items.append(text(x, y, row, size, "start", weight, fill))
        y += size + 6
    return y + 4


def device(items: list[str], cx: float, cy: float, code: str, tables: Tables, turn: tuple[int, int], key: int, step: tuple | None = None, moved: bool = False) -> float:
    """
    The wheel: the base with the onsets and the tracks of rests, the ring of front pieces and the disc of back
    pieces turned as the state says; the places read for the step are marked.
    """
    front, back = discs()
    tracks = (1, 2) if code in LISTED else (0, 1, 2)
    heads = sorted(tables.heads, key=tables.heads.get)[:N]
    rests = sorted(tables.rests, key=tables.rests.get)[: len(tracks) * N]
    rests += [""] * (len(tracks) * N - len(rests))
    h, place, a, b = (step[1], step[2], step[3], step[5]) if step else (None, None, None, None)
    rings = [{"labels": [x or "∅" for x in heads], "inner": 186, "outer": 208, "picked": h, "size": 11}]
    for n in range(len(tracks)):
        rings.append({"labels": rests[n * N : n * N + N], "inner": 166 - 20 * n, "outer": 186 - 20 * n, "fill": ("#ffffff", PALE, "#dfe4ea")[tracks[n]], "picked": place % N if step and place // N == n else None, "size": 9})
    low = 186 - 20 * len(tracks)
    rings.append({"labels": [x or "∅" for x in front], "inner": 96, "outer": low, "fill": BLUE, "offset": turn[0] % N, "picked": a, "size": 11, "turns": moved})
    rings.append({"labels": [x or "∅" for x in back], "inner": 54, "outer": 96, "fill": GREEN, "offset": (key + turn[1]) % N, "picked": b, "size": 10, "turns": moved})
    bottom = wheel(items, cx, cy, rings)
    for n, track in enumerate(tracks):
        x, y = polar(cx, cy, 176 - 20 * n, 360 / N / 2)
        items.append(f'<rect x="{x - 9:.1f}" y="{y - 7:.1f}" width="18" height="13" rx="3" fill="#ffffff" stroke="{RUST}" stroke-width="1"/>')
        items.append(text(x, y + 3, ("0", "e", "ee")[track], 9, weight="bold", fill=RUST, mono=True))
    return bottom


def sheet(items: list[str], x: float, y: float, tables: Tables, key: int, word: str | None = None) -> float:
    """
    A part of the list of common words: the columns are front pieces, the rows the back pieces as the back disc
    stands now; the cell of the word is marked.
    """
    front, back = discs()
    listed = {rank: w for w, rank in tables.signs.items()}
    cell = {signs()[rank]: w for rank, w in listed.items()}
    a, b = signs()[tables.signs[word]] if word else (0, 0)
    columns = [c for c in range(N) if front[c]]
    at = columns.index(a) if word else 0
    shown = columns[max(0, min(at - 3, len(columns) - 8)) :][:8]
    rows = list(range(max(0, min(b - 2, N - 5)), max(0, min(b - 2, N - 5)) + 5))
    pick = (rows.index(b), shown.index(a)) if word else None
    cells = [[cell.get((c, r), "")[:9] for c in shown] for r in rows]
    return table(items, x, y, [front[c] for c in shown], [f"{r + 1}. {back[(r + key) % N] or '∅'}" for r in rows], cells, pick=pick, cell=(92, 26), head=70, corner="řádek")


def cover(items: list[str], x: float, y: float, side: int, windows: list, words: dict, new: set, cell: tuple[float, float] = (104, 26), title: str = "") -> float:
    """
    The square with the grille lying on it: the windows are open and show what is written in them, the rest of
    the card covers the cells.
    """
    w, h = cell
    items.append(text(x, y - 6, title, 12, "start", "bold"))
    items.append(f'<rect x="{x - 5:.1f}" y="{y - 1:.1f}" width="{side * w + 10:.1f}" height="{side * h + 10:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>')
    for r in range(side):
        for c in range(side):
            left, top = x + c * w, y + 4 + r * h
            if (r, c) in windows:
                items.append(f'<rect x="{left + 3:.1f}" y="{top + 3:.1f}" width="{w - 6:.1f}" height="{h - 6:.1f}" fill="{MARK if (r, c) in new else "#ffffff"}" stroke="{INK}" stroke-width="1.6"/>')
                items.append(text(left + w / 2, top + h * 0.66, words.get((r, c), ""), 10 if len(words.get((r, c), "")) < 15 else 8, weight="bold", mono=True))
            elif (r, c) in words:
                items.append(text(left + w / 2, top + h * 0.66, words[r, c], 9 if len(words[r, c]) < 15 else 8, fill=SOFT, mono=True))
    return y + side * h + 22


def cells_row(items: list[str], x: float, y: float, label: str, values: list[str], fill: str, width: float, bold: bool = True) -> float:
    items.append(text(x - 8, y + 19, label, 11, "end", fill=SOFT))
    for i, value in enumerate(values):
        items.append(f'<rect x="{x + i * width:.1f}" y="{y:.1f}" width="{width:.1f}" height="28" fill="{fill}" stroke="{SOFT}" stroke-width="0.8"/>')
        items.append(text(x + i * width + width / 2, y + 19, value, 13 if len(value) * 8.4 < width - 6 else 10, weight="bold" if bold else "normal", mono=bold))
    return y + 28


def told_step(code: str, step: tuple, tables: Tables) -> list[str]:
    front, back = discs()
    part, h, place, a, count, b = step
    head, rest = onset(part)
    track = ("vnější stopě (žádné e)", "prostřední stopě (jedno e)", "vnitřní stopě (dvě e)")[count] if code not in LISTED else ("", "vnější stopě (jedno e)", "vnitřní stopě (dvě e)")[count]
    rings = 2 if code in LISTED else 3
    rests = sorted(tables.rests, key=tables.rests.get)
    first = f"Začátek slabiky je „{head or '∅'}“. Najdi ho na okraji podložky; pod ním stojí na modrém kruhu přední kus „{front[a] or '∅'}“."
    if tables.heads.get(head, N) >= N:
        first = f"Začátek „{head}“ na okraji podložky není. Bere se políčko „{sorted(tables.heads, key=tables.heads.get)[h] or '∅'}“, na které připadne při obtočení seznamu; pod ním přední kus „{front[a] or '∅'}“."
    second = f"Zbytek slabiky je „{rest}“. Leží ve {track}."
    if tables.rests.get(rest, rings * N) >= rings * N:
        second = f"Zbytek „{rest}“ je vzácný a na kroužku není. Připadne obtočením na políčko „{rests[place]}“ ve {track}; čtenář to odliší jen podle jazyka."
    return [
        first,
        second,
        f"Jdi od něj ke středu na zelený kotouč: tam stojí zadní kus „{back[b] or '∅'}“.",
    ]


def figure(code: str, made: dict, plain: list[str]) -> str:
    name, title, lead, parts, built, note = DRAWN[code]
    front, back = discs()
    tables = tables_for(code, plain)
    key = SHEETS[0]
    entry = made[code]
    items = [text(500, 30, title, 20, weight="bold")]
    y = wrapped(items, 40, 56, lead, 125, 13, fill=SOFT)
    items.append(text(20, y + 14, "1. Pomůcka v klidu", 16, "start", "bold"))
    top = y + 24
    bottom = device(items, 240, top + 250, code, tables, (0, 0), key)
    ty = top + 50
    for part in parts:
        ty = wrapped(items, 480, ty, "• " + part, 68)
    ty = wrapped(items, 480, ty + 4, "Z čeho: " + built, 64, weight="bold", fill=RUST)
    y = max(bottom, ty) + 20
    if code in LISTED:
        items.append(text(40, y, "List se seznamem častých slov (levý horní roh; řádky jsou popsané zadním kusem, který na ně teď ukazuje zelený kotouč)", 12, "start", fill=SOFT))
        y = sheet(items, 60, y + 14, tables, key) + 16
    if code in GRILLED:
        windows = [tuple(w) for w in entry["square"]["windows"]]
        y = cover(items, 60, y + 16, 4, windows, {}, set(), title="Mřížka 4 × 4: čtyři vyříznutá okénka, zbytek kryje list") + 10
        items.append(arrow(500, y - 80, 560, y - 80))
        items.append(text(570, y - 76, "po zaplnění okének otoč o čtvrt kruhu doprava", 12, "start", fill=RUST))
    y += 16
    aqua = entry["aqua"]
    items.append(text(20, y, "2. Zápis slova AQUA krok za krokem", 16, "start", "bold"))
    y += 12
    shown = [("aqua", aqua["log"][0], aqua["written"][0])]
    if code in LISTED or code in SHORTENED:
        k = next(i for i, steps in enumerate(entry["long"]["log"]) if steps[0][1] is not None and (code == "W5" or len(syllabify(entry["long"]["text"][i], VOWELS)) > 2))
        shown.append((entry["long"]["text"][k], entry["long"]["log"][k], entry["long"]["written"][k]))
    for word, steps, written in shown:
        if steps[0][1] is None:
            a, b = steps[0][3], steps[0][2]
            items.append(text(40, y + 12, f"{word.upper()} je v seznamu: sloupec „{front[a]}“, {b + 1}. řádek, na který zelený kotouč teď ukazuje zadním kusem „{back[(b + key) % N] or '∅'}“.", 13, "start"))
            y = sheet(items, 60, y + 50, tables, key, word) + 6
            items.append(text(60, y + 14, f"napiš: {front[a]} + {back[(b + key) % N] or '∅'}  =  {written}", 17, "start", "bold", mono=True))
            y += 40
            continue
        if word != "aqua":
            left = "-".join(syllabify(word, VOWELS))
            items.append(text(20, y + 8, f"Slovo, které se skládá na kotouči: {word.upper()} ({left})" + (", píše se jen první a poslední slabika" if code in SHORTENED else ""), 14, "start", "bold"))
            y += 22
        for step in steps:
            top = y + 10
            bottom = device(items, 240, top + 250, code, tables, (0, 0), key, step)
            ty = top + 60
            items.append(text(480, ty, f"slabika {step[0]}", 16, "start", "bold"))
            ty += 26
            for row in told_step(code, step, tables):
                ty = wrapped(items, 480, ty, row, 68)
            items.append(text(480, ty + 22, f"napiš: {front[step[3]] or '∅'} + {'e' * step[4] or '∅'} + {back[step[5]] or '∅'}", 17, "start", "bold", mono=True))
            y = max(bottom, ty + 30) + 10
        order = " → ".join(step[0] for step in steps)
        if code == "W6":
            items.append(text(40, y + 8, f"Pořadí podle modrého kruhu od ukazatele: {order}. Slabiky se napíšou takhle za sebou.", 13, "start", fill=RUST))
            y += 24
        items.append(text(40, y + 12, f"{word.upper()} se napíše jako jedno slovo:  {written}", 17, "start", "bold", mono=True))
        y += 36
    if code == "W2":
        last = aqua["log"][0][-1]
        turn = (last[5], last[3])
        top = y + 10
        bottom = device(items, 240, top + 250, code, tables, turn, key, moved=True)
        ty = wrapped(items, 480, top + 60, f"Po slově AQUA: před posledním zadním kusem „{back[last[5]] or '∅'}“ stojí na zeleném kotouči {last[5]} kusů, modrý kruh se tedy otočí o {last[5]} políček. Před posledním předním kusem „{front[last[3]] or '∅'}“ stojí na modrém kruhu {last[3]} kusů, zelený kotouč se otočí o {last[3]} políček.", 68)
        ty = wrapped(items, 480, ty, "V téhle poloze se píše další slovo (VITAE).", 68, weight="bold")
        y = max(bottom, ty) + 20
    if code in GRILLED:
        windows = [tuple(w) for w in entry["square"]["windows"]]
        words = entry["long"]["written"]
        items.append(text(20, y + 8, "Slova věty se píšou do okének; po čtyřech slovech se mřížka otočí", 14, "start", "bold"))
        y += 30
        placed, k = {}, 0
        for n, position in enumerate(entry["square"]["positions"]):
            new = set()
            for cell in position:
                placed[tuple(cell)] = words[k]
                new.add(tuple(cell))
                k += 1
            left = 40 + (n % 2) * 480
            bottom = cover(items, left, y + (n // 2) * 150, 4, new, dict(placed), new, title=f"{n + 1}. poloha: slova {k - 3} až {k}")
        y = bottom + 10
    y += 10
    items.append(text(20, y, "3. Výsledek", 16, "start", "bold"))
    y += 12
    phrase = entry["phrase"]
    width = 150
    y = cells_row(items, 170, y, "slovo textu", phrase["text"], "#ffffff", width, False)
    y = cells_row(items, 170, y, "jak se čte", phrase["spoken"], "#ffffff", width, False)
    y = cells_row(items, 170, y, "tenhle arch", phrase["written"], MARK, width)
    y = cells_row(items, 170, y, "jiný arch", phrase["other"], GREEN, width) + 14
    if code in GRILLED:
        items.append(text(20, y + 12, "Čtverec opsaný po řádcích (věta o šestnácti slovech)" + (", se švem" if code == "W8" else ""), 14, "start", "bold"))
        y += 22
        for r in range(4):
            y = cells_row(items, 170, y, f"{r + 1}. řádek", entry["square"]["copied"][4 * r : 4 * r + 4], MARK, 190)
        y += 14
    y = wrapped(items, 40, y + 14, note, 125, 13)
    return svg(1000, int(y + 10), items)


def figures() -> None:
    made = json.loads((STORE / "examples.json").read_text())
    plain = [w for w in read_text(REFERENCE) if w][:OUTPUT]
    PICTURES.mkdir(parents=True, exist_ok=True)
    for code in MACHINES:
        (PICTURES / f"{DRAWN[code][0]}.svg").write_text(figure(code, made, plain), encoding="utf-8")
        print(f"  {DRAWN[code][0]}.svg")


if __name__ == "__main__":
    main()
