"""
Where in the word does the colour of the page live: in the frame (start + end) or in the core?

The manuscript's page colour is 0.13 to 0.19 (word_order_operations: the mean count per inner word of a line of the
text's three commonest units, R squared of the page minus the page labels permuted), every candidate built on a
language at most 0.05 (data/word_order_operations_run.txt). I112: the colour of a line is the share of two loops,
the count of e and the share of A words, features of both frame and core. RemoteFox, 6 Oct 2026: "an outer wheel
set by pages" (remotefox_teorie.md, line ~201). Colour mainly in the frame -> the page setting picks the frame (his
outer wheel); mainly in the core -> the setting changes the content too, another machine.

Reading  one loader: box.sources under the battery's transcription and alphabet (his readings of the scan where he
         made them, ZL elsewhere, by default), paragraph text, every word the units of its main spelling, a word type
         in the reading the MDL inventory of cipher_units codes cheapest; hands 1, 2, 3, each its first 10 000 tokens
         (box.language.word_order.manuscript_hands); the manuscript again with rs_hook (a bare r or s read as
         either). Draws: one random stream per unit (a hand, a Latin text; box.control.streams).
Split    cipher_units_slots.slots(word, "units2"), the split of step 4 (word_order_operations' s-e and c-e): the
         first two units the start, the last two the end, the rest the core (empty for words of up to 4 units).
         frame = start + end. "units1" (one unit each side) as the sensitivity: its core is larger.
Measure  word_order_operations.page_colour, imported unchanged, on the text with every word replaced by one of its
         parts (whole / start / end / frame / core); the measure picks the three commonest units of that part.
Null of the place   the same number of units per word picked at random places of the word (RANDOM_SPLITS draws):
         "rnd frame" has as many units as the frame, "rnd core" as the core. A colour spread evenly over the word
         gives frame = rnd frame and core = rnd core; a colour in the frame gives frame > rnd frame and core <
         rnd core, a colour in the core the opposite. The excess frame - rnd frame and core - rnd core is the verdict.
Null of the page    the manuscript's words dealt across the hand (word_order_operations.shuffled_across): every
         part's colour must go.
Controls Latin from every latin_* text of data/period enciphered as word_order_operations' base (fixed
         substitution into the 30 commonest units, start of the seam table in half of the words, local errors) on the
         lines and pages of hand 2; then a page setting planted: every page draws one plain letter by the text's
         letter frequencies, its cipher unit is written into PLANT_SHARE of the words of 4 units or more, "frame
         plant" in front of the word, "core plant" at a random place of the core (index 2 .. n-2). The frame plant
         must show its colour in the frame, the core plant in the core, the plain base in neither (negative control).
Second   "e book words" (word_order_operations: one plain letter a word in 15 % of the words, the rest filler of the
         book's words drawn by the seam row of the word before) against "e page words": the filler drawn from the
         words of the same page of hand 2 (the plant's shape), by the seam row inside the page when that row has
         PAGE_ROW_FLOOR words, else from the whole page. Does it bring back the colour? Measured with
         word_order_operations.measure_text in full (the fit of 15 measures).
Adjacent the share of neighbouring pairs in a line that are the same word, per hand, against the words shuffled
         inside their lines (ADJACENT_SHUFFLES): below the null = "neighbours below chance"; at or above = the
         negative link word of word_order_operations is the bias of the plug-in MI.
Examples per hand the starts, ends and cores (units2) whose share among the inner words of a line the page explains
         best (R squared minus the permuted pages, the same r_squared), with the page where they are commonest.
What is merged   nothing (no M1 merge of the starts).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/page_colour_slots.py [--transcription zl] [--alphabet rs_hook] > page_colour_slots_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from box.control import streams
from box.language import word_order

COST = "heavy"
SEED = 2610
SIZE = word_order.SIZE
PLANT_SHARE = 0.5
RANDOM_SPLITS = 5
PAGE_ROW_FLOOR = 5
ADJACENT_SHUFFLES = 200
EXAMPLE_PIECES = 15
EXAMPLES_SHOWN = 5
MIN_PAGE_LINES = 8
DEFINITIONS = ("units2", "units1")
PARTS = ("whole", "start", "end", "frame", "core", "rnd frame", "rnd core")
PERIOD = Path("period")
PREDICTION = """\
Prediction (written before the run; the hands' whole colour 0.13 to 0.19 and the Latin base's <= 0.05 known from
word_order_operations; nothing of the split known):
  frame plant     whole colour 0.05 to 0.20; frame > rnd frame, core < rnd core (frame excess > 0 > core excess).
  core plant      core > rnd core, frame < rnd frame (core excess > 0 > frame excess); core colour above the frame's.
  Latin base      every part <= 0.03 (no colour anywhere).
  hands           (I57: the page shifts which endings are written; I112: e and the loops, both frame and core) the
                  colour in both parts, more of it in the frame: frame excess > 0 for hands 2 and 3, core excess
                  near 0 or below; end colour above the start colour; units1 the same direction.
  hands shuffled  every part within -0.01 to 0.01.
  e page words    colour back to 0.06 to 0.12 (85 % of the words are the page's own), e book words about 0; the rest of
                  the fit of e book words kept (12 or 13 of 15).
  adjacent        hands at or a little below the in-line null (word_order_operations' link word -0.12 to -0.22 is
                  mostly the plug-in bias; iid texts gave -0.055 to -0.089).
Checks (pass rules, fixed before the run):
  K1 frame plant: median frame excess > 0 and median core excess < 0 over the Latin texts (units2).
  K2 core plant: median core excess > 0 and median frame excess < 0 (units2).
  K3 negative: the Latin base's median whole, frame and core colour all <= 0.03.
  K4 page null: every part of every shuffled hand within -0.01 to 0.01.
Verdict rule (fixed before the run), units2, only when K1 to K4 pass: frame when the frame excess > 0 and the core
  excess < 0 in all three hands; core when the opposite; else both (the larger excess named)."""
TOOL_CHANGES = """\
Changes of the tool after a test run (none of them after a look at the manuscript's split):
  1. PLANT_SHARE 0.5 picked on a Latin-only calibration run (every 5th text, manuscript not run) among 0.25 / 0.5 /
     0.75 so that the plants' whole colour lies near the hands' (0.13 to 0.19): median whole colour of the frame /
     core plant 0.050 / 0.050, 0.183 / 0.147, 0.227 / 0.230. The checks K1 and K2 were seen at 0.5 in that run."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the colour of frame and core per hand against the place null, the checks K1 to K4."""
    found = analyse(setting)
    checks = found["checks"]
    passed = all(checks.values())
    frame, core = found["frame"], found["core"]
    numbers = []
    for h in cu.HANDS:
        numbers += [
            result.Number(f"whole {h}", found["whole"][h], "", f"barva stránky celého slova, ruka {h}"),
            result.Number(f"frame excess {h}", frame[h], "", f"přebytek rámu nad náhodnými místy, ruka {h}"),
            result.Number(f"core excess {h}", core[h], "", f"přebytek jádra nad náhodnými místy, ruka {h}"),
        ]
    where = {"frame": "v rámu", "core": "v jádru", "both": "v rámu i v jádru"}[found["verdict"]]
    said = lambda values: " / ".join(result.czech(values[h]) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="page_colour_slots",
        title="Barva stránky v rámu a v jádru",
        question="Leží barva stránky v rámu slova (začátek + konec), nebo v jádru?",
        sentence=f"Barva stránky celého slova ruce 1 / 2 / 3 {said(found['whole'])}; přebytek rámu nad stejným počtem jednotek z náhodných míst {said(frame)}, jádra {said(core)} (dělení units2): barva leží {where}.",
        numbers=tuple(numbers),
        null="stejný počet jednotek z náhodných míst slova (5 losů); slova přeházená přes ruku pro barvu vůbec",
        check=result.Check(passed, "zasazené nastavení stránky do rámu / do jádra latiny se musí ukázat ve své části, latina bez nastavení nikde, přeházená ruka nikde: " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in checks.items()) + ".", bounds=found["bounds"]),
        verdict=result.DESCRIPTION if passed else result.CHECK_FAILED,
        facts=("I201",),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky; vedle háček r/s",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride, args.plant_share, args.skip_manuscript, args.skip_filler)


def analyse(setting: sources.Sources, stride: int = 1, plant_share: float = PLANT_SHARE, skip_manuscript: bool = False, skip_filler: bool = False) -> dict:
    """The whole run as the printout shows it; returns the hands' colours, the excesses (units2), the checks, the verdict."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = word_order.manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    pooled = cv.Lines("hands 1-3", [line for h in hands.values() for line in h.lines], [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = word_order.BookWords.of(pooled, streams.rng(SEED, "book"))
    shape = hands["hand 2"]
    page_words = PageWords.of(shape)

    manuscript: dict[str, dict[str, dict[str, float]]] = {}
    if not skip_manuscript:
        print("\n" + "=" * 110 + "\nMANUSCRIPT: page colour of each part of the word")
        hooked = hands_rs_hook(setting)
        for name, text in hands.items():
            manuscript[name] = colour_parts(text, streams.rng(SEED, name))
            shuffled = f"{name}, shuffled across the hand"
            manuscript[shuffled] = colour_parts(word_order.shuffled_across(text, streams.rng(SEED, shuffled)), streams.rng(SEED, shuffled, "colour"))
        for name, text in hooked.items():
            manuscript[name] = colour_parts(text, streams.rng(SEED, name))
        print_parts(manuscript)
        print_units(hands)
        print(f"  [{time.time() - started:.0f} s]")

        print("\n" + "=" * 110 + "\nEXAMPLES: the pieces (units2) whose share in a line the page explains best (R2 page - null)")
        for name, text in hands.items():
            print_examples(name, text, streams.rng(SEED, "examples", name))

        print("\n" + "=" * 110 + f"\nADJACENT SAME WORD in a line, against the words shuffled inside their lines ({ADJACENT_SHUFFLES}x)")
        for name, text in [*hands.items(), *hooked.items()]:
            print_adjacent(name, text, streams.rng(SEED, "adjacent", name))
        print(f"  [{time.time() - started:.0f} s]")

    paths = sorted(PERIOD.glob("latin_*.txt"))[::stride]
    print("\n" + "=" * 110 + f"\nLATIN: {len(paths)} texts, plant share {plant_share}")
    latin: dict[str, list[dict[str, dict[str, float]]]] = {c: [] for c in ("0 base", "frame plant", "core plant", "e book words", "e page words")}
    fits: dict[str, list[dict[str, float]]] = {"e book words": [], "e page words": []}
    for k, path in enumerate(paths, 1):
        rng = streams.rng(SEED, path.stem)
        words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)]
        ciphers = {"text": word_order.Cipher.of([tuple(w) for w in words], seam, units, rng)}
        base = word_order.build("0 base", words, [], ciphers, shape, seam, units, book, rng)
        frequencies = Counter(c for w in words[:SIZE] for c in w)
        latin["0 base"].append(colour_parts(base, rng))
        for mode in ("frame", "core"):
            latin[f"{mode} plant"].append(colour_parts(planted(base, mode, ciphers["text"], frequencies, plant_share, rng), rng))
        if not skip_filler:
            book_filler = word_order.build("e book words", words, [], ciphers, shape, seam, units, book, rng)
            page_filler = write_page_filler([c for w in words for c in w], shape, seam, units, book, page_words, rng)
            for name, text in (("e book words", book_filler), ("e page words", page_filler)):
                latin[name].append(colour_parts(text, rng))
                fits[name].append(word_order.measure_text(text, rng))
        print(f"  {k}/{len(paths)} {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
    print_latin(latin)
    if not skip_filler and not skip_manuscript:
        measured = {f"hand {h}": word_order.measure_text(hands[f"hand {h}"], streams.rng(SEED, "fit", h)) for h in cu.HANDS}
        print("\n  the I140 mode, the filler from the book against from the same page of hand 2: word_order_operations.measure_text")
        word_order.print_summary("latin", fits, measured)
        word_order.report_fit("latin", fits, measured)
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS AND VERDICT")
    found = report(latin, manuscript)
    print(f"\n[done in {time.time() - started:.0f} s]")
    found["banner"] = banner
    found["whole"] = {h: manuscript[f"hand {h}"]["units2"]["whole"] for h in cu.HANDS} if manuscript else {}
    return found


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test)")
    parser.add_argument("--plant-share", type=float, default=PLANT_SHARE)
    parser.add_argument("--skip-manuscript", action="store_true", help="the Latin side only (calibration of the plant)")
    parser.add_argument("--skip-filler", action="store_true", help="without the e book words / e page words candidates")
    return parser.parse_args()


def hands_rs_hook(setting: sources.Sources) -> dict[str, word_order.Written]:
    """word_order.manuscript_hands with a bare r or s read as either."""
    return {f"{name}, rs_hook": text for name, text in word_order.manuscript_hands(setting.hooked()).items()}


def colour_parts(text: word_order.Written, rng: random.Random) -> dict[str, dict[str, float]]:
    """page_colour of the text with every word replaced by each of its parts, per definition."""
    out = {}
    for definition in DEFINITIONS:
        split = {w: cus.slots(cus.Word(w, ()), definition)[0] for line in text.lines for w in line}
        row = {"whole": word_order.page_colour(text, rng)}
        row["start"] = word_order.page_colour(mapped(text, lambda w: split[w][0]), rng)
        row["end"] = word_order.page_colour(mapped(text, lambda w: split[w][2]), rng)
        row["frame"] = word_order.page_colour(mapped(text, lambda w: split[w][0] + split[w][2]), rng)
        row["core"] = word_order.page_colour(mapped(text, lambda w: split[w][1]), rng)
        rnd_frame = rnd_core = 0.0
        for _ in range(RANDOM_SPLITS):
            frame_part, core_part = random_split(text, split, rng)
            rnd_frame += word_order.page_colour(frame_part, rng) / RANDOM_SPLITS
            rnd_core += word_order.page_colour(core_part, rng) / RANDOM_SPLITS
        row["rnd frame"], row["rnd core"] = rnd_frame, rnd_core
        out[definition] = row
    return out


def mapped(text: word_order.Written, part) -> word_order.Written:
    return word_order.Written(text.name, [[part(w) for w in line] for line in text.lines], text.pages, text.paragraphs)


def random_split(text: word_order.Written, split: dict, rng: random.Random) -> tuple[word_order.Written, word_order.Written]:
    """Every token: as many units as its core picked at random places (kept in order), the rest the frame-sized part."""
    frames, cores = [], []
    for line in text.lines:
        f, c = [], []
        for w in line:
            picked = set(rng.sample(range(len(w)), len(split[w][1])))
            f.append(tuple(u for i, u in enumerate(w) if i not in picked))
            c.append(tuple(u for i, u in enumerate(w) if i in picked))
        frames.append(f)
        cores.append(c)
    return (word_order.Written(text.name, frames, text.pages, text.paragraphs), word_order.Written(text.name, cores, text.pages, text.paragraphs))


def planted(base: word_order.Written, mode: str, cipher: word_order.Cipher, frequencies: Counter, share: float, rng: random.Random) -> word_order.Written:
    """A page setting: one plain letter per page (by frequency), its unit in front of (frame) or inside the core of share of the words of 4+ units."""
    letters, weights = list(frequencies), list(frequencies.values())
    unit_of = {page: cipher.substitution[rng.choices(letters, weights)[0]] for page in sorted(set(base.pages))}
    lines = []
    for line, page in zip(base.lines, base.pages):
        out = []
        for w in line:
            if len(w) >= 4 and rng.random() < share:
                k = 0 if mode == "frame" else rng.randrange(2, len(w) - 1)
                w = w[:k] + (unit_of[page],) + w[k:]
            out.append(w)
        lines.append(out)
    return word_order.Written(f"{mode} plant", lines, base.pages, base.paragraphs)


class PageWords:
    """The words of each page of the shape, by the last unit of the word before in the line."""

    def __init__(self, rows: dict[str, dict[str, list[cu.Units]]], whole: dict[str, list[cu.Units]]):
        self.rows = rows
        self.whole = whole

    @classmethod
    def of(cls, shape: word_order.Written) -> PageWords:
        rows: dict[str, dict[str, list]] = {}
        whole: dict[str, list] = {}
        for line, page in zip(shape.lines, shape.pages):
            previous = cv.START
            for w in line:
                rows.setdefault(page, {}).setdefault(previous, []).append(w)
                whole.setdefault(page, []).append(w)
                previous = w[-1]
        return cls(rows, whole)

    def draw(self, page: str, previous: str, rng: random.Random) -> cu.Units:
        row = self.rows[page].get(previous, [])
        return rng.choice(row if len(row) >= PAGE_ROW_FLOOR else self.whole[page])


def write_page_filler(letters: list[str], shape: word_order.Written, seam: cv.SeamTable, units: list[str], book: word_order.BookWords, page_words: PageWords, rng: random.Random) -> word_order.Written:
    """word_order_operations.write_filler ("e book words") with the filler drawn from the words of the same page of the shape."""
    alphabet = sorted(set(letters))
    content = dict(zip(alphabet, rng.sample(book.commonest, len(alphabet))))
    plain = iter(letters)
    lines, pages, paragraphs = [], [], []
    for slot in word_order.lay_out(SIZE, shape):
        page = slot.page.split(":", 1)[1]
        previous = cv.START
        line = []
        for _ in range(slot.length):
            letter = next(plain, None) if rng.random() < word_order.CONTENT_SHARE else None
            core = content[letter] if letter is not None else page_words.draw(page, previous, rng)
            word = word_order.with_errors((), core, seam, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return word_order.Written("e page words", lines, pages, paragraphs)


def print_parts(rows: dict[str, dict[str, dict[str, float]]]) -> None:
    for definition in DEFINITIONS:
        print(f"\n  split {definition}")
        print(f"  {'text':40}" + "".join(f"{p:>10}" for p in PARTS) + f"{'frame exc':>11}{'core exc':>10}")
        for name, row in rows.items():
            r = row[definition]
            print(f"  {name[:39]:40}" + "".join(f"{fmt(r[p]):>10}" for p in PARTS) + f"{fmt(r['frame'] - r['rnd frame']):>11}{fmt(r['core'] - r['rnd core']):>10}")


def print_units(hands: dict[str, word_order.Written]) -> None:
    """Which three units the colour measure takes in each part (units2), and how many units a word has per part."""
    print("\n  the three commonest units the measure takes (units2), and the mean units per word")
    for name, text in hands.items():
        tokens = [w for line in text.lines for w in line]
        split = [cus.slots(cus.Word(w, ()), "units2")[0] for w in tokens]
        parts = {"whole": tokens, "frame": [s + e for s, _, e in split], "core": [c for _, c, _ in split]}
        cells = []
        for part, words in parts.items():
            top = [u for u, _ in Counter(u for w in words for u in w).most_common(word_order.COLOUR_UNITS)]
            cells.append(f"{part} {' '.join(cu.show((u,)) for u in top)} ({np.mean([len(w) for w in words]):.2f} units)")
        print(f"  {name:8} " + "   ".join(cells) + f"   words with an empty core {np.mean([not c for _, c, _ in split]):.2f}")


def print_examples(name: str, text: word_order.Written, rng: random.Random) -> None:
    rows = [(line[1:-1], page) for line, page in zip(text.lines, text.pages) if len(line) >= word_order.MIN_LINE_WORDS]
    labels = cus.encode([page for _, page in rows])
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = [nrng.permutation(labels) for _ in range(word_order.COLOUR_DRAWS)]
    lines_on = Counter(page for _, page in rows)
    print(f"\n  {name}: {len(rows)} lines, {len(lines_on)} pages")
    for k, slot in enumerate(("start", "core", "end")):
        pieces = Counter(cus.slots(cus.Word(w, ()), "units2")[0][k] for inner, _ in rows for w in inner)
        pieces.pop((), None)
        scored = []
        for piece, _ in pieces.most_common(EXAMPLE_PIECES):
            x = np.array([sum(cus.slots(cus.Word(w, ()), "units2")[0][k] == piece for w in inner) / len(inner) for inner, _ in rows])
            excess = word_order.r_squared(labels, x) - float(np.mean([word_order.r_squared(h, x) for h in nulls]))
            by_page = {}
            for (inner, page), v in zip(rows, x):
                by_page.setdefault(page, []).append(v)
            means = {p: float(np.mean(v)) for p, v in by_page.items() if lines_on[p] >= MIN_PAGE_LINES}
            high, low = max(means, key=means.get), min(means, key=means.get)
            scored.append((excess, piece, float(x.mean()), high, means[high], low, means[low]))
        scored.sort(reverse=True)
        shown = "; ".join(f"{cu.show(p)} {e:.3f} (mean {m:.2f}, {hp} {hv:.2f}, {lp} {lv:.2f})" for e, p, m, hp, hv, lp, lv in scored[:EXAMPLES_SHOWN])
        print(f"    {slot:5} {shown}")


def print_adjacent(name: str, text: word_order.Written, rng: random.Random) -> None:
    def share(lines: list[list[cu.Units]]) -> float:
        pairs = [(a, b) for line in lines for a, b in zip(line, line[1:])]
        return sum(a == b for a, b in pairs) / len(pairs)

    observed = share(text.lines)
    null = np.array([share([rng.sample(line, len(line)) for line in text.lines]) for _ in range(ADJACENT_SHUFFLES)])
    pairs = sum(max(len(line) - 1, 0) for line in text.lines)
    below = float(np.mean(null <= observed))
    print(f"  {name:18} pairs {pairs:5}  same word {observed:.4f} ({round(observed * pairs)})  null {null.mean():.4f} [{np.quantile(null, 0.025):.4f} {np.quantile(null, 0.975):.4f}]  ratio {observed / null.mean():.2f}  z {(observed - null.mean()) / (null.std() or 1e-9):+.1f}  share of shuffles <= observed {below:.3f}")


def print_latin(latin: dict[str, list[dict[str, dict[str, float]]]]) -> None:
    for definition in DEFINITIONS:
        print(f"\n  split {definition}: median [min max] over the texts")
        print(f"  {'candidate':14}" + "".join(f"{p:>22}" for p in PARTS) + f"{'frame exc':>22}{'core exc':>22}")
        for candidate, rows in latin.items():
            if not rows:
                continue
            values = {p: [r[definition][p] for r in rows] for p in PARTS}
            values["frame exc"] = [r[definition]["frame"] - r[definition]["rnd frame"] for r in rows]
            values["core exc"] = [r[definition]["core"] - r[definition]["rnd core"] for r in rows]
            print(f"  {candidate:14}" + "".join(f"{word_order.cell(v):>22}" for v in values.values()))


def report(latin: dict[str, list[dict[str, dict[str, float]]]], manuscript: dict[str, dict[str, dict[str, float]]]) -> dict:
    """Prints the checks and the verdict per split; returns the checks, the units2 excesses per hand and the units2 verdict."""
    def med(candidate: str, key: str, definition: str = "units2") -> float:
        rows = [r[definition] for r in latin[candidate]]
        if key == "frame exc":
            return float(np.median([r["frame"] - r["rnd frame"] for r in rows]))
        if key == "core exc":
            return float(np.median([r["core"] - r["rnd core"] for r in rows]))
        return float(np.median([r[key] for r in rows]))

    k1 = med("frame plant", "frame exc") > 0 > med("frame plant", "core exc")
    k2 = med("core plant", "core exc") > 0 > med("core plant", "frame exc")
    k3 = all(med("0 base", p) <= 0.03 for p in ("whole", "frame", "core"))
    print(f"  K1 frame plant: frame excess {med('frame plant', 'frame exc'):+.4f}, core excess {med('frame plant', 'core exc'):+.4f}  -> {'pass' if k1 else 'FAIL'}")
    print(f"  K2 core plant: core excess {med('core plant', 'core exc'):+.4f}, frame excess {med('core plant', 'frame exc'):+.4f}  -> {'pass' if k2 else 'FAIL'}")
    print(f"  K3 Latin base: whole {med('0 base', 'whole'):+.4f}, frame {med('0 base', 'frame'):+.4f}, core {med('0 base', 'core'):+.4f}  -> {'pass' if k3 else 'FAIL'}")
    excess = lambda candidate, part: [r["units2"][part] - r["units2"][f"rnd {part}"] for r in latin[candidate]]  # noqa: E731
    bounds = [
        result.bound("K1 frame", excess("frame plant", "frame"), "> 0", label="K1 zasazení do rámu, přebytek rámu"),
        result.bound("K1 core", excess("frame plant", "core"), "< 0", label="K1 zasazení do rámu, přebytek jádra"),
        result.bound("K2 core", excess("core plant", "core"), "> 0", label="K2 zasazení do jádra, přebytek jádra"),
        result.bound("K2 frame", excess("core plant", "frame"), "< 0", label="K2 zasazení do jádra, přebytek rámu"),
        *(result.bound(f"K3 {p}", [r["units2"][p] for r in latin["0 base"]], "<= 0.03", label=f"K3 latina bez nastavení, barva {p}") for p in ("whole", "frame", "core")),
    ]
    if not manuscript:
        return {"checks": {"K1": k1, "K2": k2, "K3": k3}, "bounds": tuple(bounds)}

    shuffled = [manuscript[f"hand {h}, shuffled across the hand"][d] for h in cu.HANDS for d in DEFINITIONS]
    worst = max(abs(r[p]) for r in shuffled for p in PARTS)
    k4 = worst <= 0.01
    print(f"  K4 page null: the largest |colour| of any part of a shuffled hand {worst:.4f}  -> {'pass' if k4 else 'FAIL'}")
    bounds.append(result.bound("K4", [abs(r[p]) for r in shuffled for p in PARTS], "<= 0.01", label="K4 největší |barva| přeházené ruky", summary="every"))
    found: dict = {"checks": {"K1": k1, "K2": k2, "K3": k3, "K4": k4}, "bounds": tuple(bounds)}
    for definition in DEFINITIONS:
        rows = {h: manuscript[f"hand {h}"][definition] for h in cu.HANDS}
        frame = {h: r["frame"] - r["rnd frame"] for h, r in rows.items()}
        core = {h: r["core"] - r["rnd core"] for h, r in rows.items()}
        if all(frame[h] > 0 > core[h] for h in cu.HANDS):
            verdict = "frame"
        elif all(core[h] > 0 > frame[h] for h in cu.HANDS):
            verdict = "core"
        else:
            verdict = "both"
        line = "  ".join(f"hand {h} frame {frame[h]:+.4f} core {core[h]:+.4f}" for h in cu.HANDS)
        valid = "" if (k1 and k2 and k3 and k4) else "  (checks failed: no verdict)"
        print(f"  {definition}: {line}  -> {verdict}{valid}")
        if definition == "units2":
            found.update(frame=frame, core=core, verdict=verdict)
    return found


def fmt(x: float) -> str:
    return "-" if not math.isfinite(x) else f"{x:.3f}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
