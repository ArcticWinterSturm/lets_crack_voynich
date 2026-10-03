"""
Keywords in a head cipher: can the best cipher so far be mended where it fails?

head_ciphers.py: "first two letters -> core, last letter -> class of ending, the ending chosen so that it runs
into the next word" over a list without sentences passes 16 of 21 facts and fails on one-off words, bursts of
frequent words, coupling across the line end, the top-10 coverage and ABA. Three mends that follow from what
the manuscript does (2 Oct 2026):
- "content": the DROP most frequent words of the plaintext are left out (keywords without function words), so
  that the frequent written words are topical,
- "glue": two neighbouring words of a line are written without a space with probability GLUE (in the manuscript
  a third of the one-off words are two words written together),
- the free ending never looks across the line end.
The plaintext keeps its order of topics: words are shuffled only inside blocks of 300.

For the first text of every fifth language group, for every cipher and combination of mends: facts passed out
of 21 (median, best) and which facts fail how often.

Cipher "mixed": a plaintext word seen at most RARE times in the text (a name, a rare thing) is written more
fully (its first three consonants and last vowel), a common word by its first two letters and last letter.

With the argument "bursty": the same cipher over the BURSTY texts whose frequent words cluster most in the
plaintext itself (data/burst_scan.tsv), to see whether a source with its own change of favourite words from
place to place carries it through the cipher; reported per text with the value before and after.

With the argument "ordered": no shuffling at all. The plaintext keeps its order and only loses its 0, 200 or
500 most frequent words (a writer who notes the keywords and skips the common words), for the first text of
every language group; reported: facts passed and the word-bigram gain (Voynich at most 0.025).

With the argument "marks": the common words are not left out but written with a few marks: the 200 most frequent
words of the plaintext become one of 4, 8 or 16 short forms (by their rank), the rest goes through the cipher,
nothing is shuffled. Reported as for "ordered", with the top-10 coverage and the share of one-off words.

With the argument "combo": the marks together with the fuller writing of rare words ("mixed") and with a
stronger taste for endings that changes from sheet to sheet, on the first text of every fifth language group.

With the argument "repeats": the unshuffled ciphers again, measured for repeated runs of words: positions out
of 1000 that lie inside a run of 2, 3, 4 or 5 words standing twice in the first 10 000 words; next to it the
same for Voynich A and B (in the alphabet the cipher writes in) and for the plaintexts themselves.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/keyword_cipher.py [bursty | ordered | repeats]
"""

from __future__ import annotations

import sys
import csv
import math
import random
import statistics
from pathlib import Path
from facts import FACTS
from facts import Context
from head_ciphers import cut
from head_ciphers import rank
from head_ciphers import BETA
from head_ciphers import LINE
from head_ciphers import SHEET
from head_ciphers import TASTE
from head_ciphers import WORDS
from gen_a import boundary_lift
from head_ciphers import OUTPUT
from order_null import split as split_prefix
from head_ciphers import CHOICES
from head_ciphers import CLASSES
from collections import Counter
from lm_gain import read_text
from word_parts import split
from bruteforce import prefixed
from multiprocessing import Pool
from order_null import prefix_table
from lines import voynich_paragraphs

CIPHERS = ("two+last", "skeleton+vowel")
MENDS = {
    "list + flow (as before)": (0, 0.0, False),
    "+ line end": (0, 0.0, True),
    "+ line end + glue": (0, 0.07, True),
    "+ line end + content 50": (50, 0.0, True),
    "+ line end + content 50 + glue": (50, 0.07, True),
    "+ line end + content 150 + glue": (150, 0.07, True),
}
ORDERED = {"ordered, all words": (0, 0.0, True), "ordered, content 200": (200, 0.0, True), "ordered, content 500": (500, 0.0, True)}
MARKS = {"ordered, common 200 as 4 marks": (0, 0.0, True), "ordered, common 200 as 8 marks": (0, 0.0, True), "ordered, common 200 as 16 marks": (0, 0.0, True), "ordered, common 50 as 4 marks": (0, 0.0, True)}
COMBO = {"ordered, common 200 as 8 marks": (0, 0.0, True), "ordered, common 200 as 8 marks, taste 1.5": (0, 0.0, True), "ordered, common 200 as 8 marks, taste 2.5": (0, 0.0, True), "ordered, common 200 as 4 marks, taste 1.5": (0, 0.0, True)}
STEP = 5
BURSTY = 20
MARK = "§"
RARE = 2
WATCHED = ("frequent words in bursts", "hapax share", "top-10 word coverage", "word entropy (bits)", "ABA vs last-glyph chain")

Word = tuple[str, ...]


def main() -> None:
    if sys.argv[1:] == ["bursty"]:
        bursty()
        return
    if sys.argv[1:] == ["ordered"]:
        ordered()
        return
    if sys.argv[1:] == ["marks"]:
        ordered(MARKS)
        return
    if sys.argv[1:] == ["combo"]:
        combo()
        return
    if sys.argv[1:] == ["repeats"]:
        repeats()
        return
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = sorted(groups.values())[::STEP]
    jobs = [(name, cipher, mend) for name in names for cipher in CIPHERS for mend in MENDS]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    print(f"  {len(names)} texts; facts passed out of {len(FACTS)} (median, best) and facts failed in more than half of the texts")
    for cipher in CIPHERS:
        for mend in MENDS:
            mine = [(passed, name, failed) for name, c, m, passed, failed, _ in rows if c == cipher and m == mend]
            if not mine:
                continue
            best = max(mine)
            often = Counter(f for _, _, failed in mine for f in failed)
            common = [f"{f} ({n})" for f, n in often.most_common() if n > len(mine) / 2]
            print(f"   {cipher:<16}{mend:<34}{statistics.median(p for p, _, _ in mine):>5} {best[0]:>3} ({best[1][:26]}; fails: {', '.join(best[2])[:110]})")
            print(f"   {'':<50}often: {', '.join(common)[:190]}")


def ordered(mends: dict | None = None) -> None:
    mends = mends or ORDERED
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    jobs = [(name, "two+last", mend) for name in sorted(groups.values()) for mend in mends]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    gain = "word-bigram gain (bits)"
    for mend in mends:
        mine = sorted((r for r in rows if r[2] == mend), key=lambda r: r[5][gain])
        gains = [r[5][gain] for r in mine]
        print(f"\n   two+last, {mend}: {len(mine)} texts; word gain 5 % {gains[len(gains) // 20]:.3f}, median {statistics.median(gains):.3f}; at most 0.025 in {sum(g <= 0.025 for g in gains)}; facts passed median {statistics.median(r[3] for r in mine)}, best {max(r[3] for r in mine)}")
        for watched in WATCHED:
            values = sorted(r[5][watched] for r in mine)
            fact = next(f for f in FACTS if f.name == watched)
            print(f"     {watched:<28} median {statistics.median(values):.2f}, inside {fact.low:g}-{fact.high:g} in {sum(fact.low <= v <= fact.high for v in values)} of {len(values)}")
        for name, _, _, passed, failed, values in mine[:8]:
            print(f"     {name[:44]:<46}gain {values[gain]:.3f}   {passed:>2}   fails: {', '.join(failed)[:120]}")
        top = sorted(mine, key=lambda r: -r[3])[:4]
        print("     most facts: " + "; ".join(f"{r[1 - 1][:30]} {r[3]} (gain {r[5][gain]:.3f})" for r in top))


def repeats() -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = sorted(groups.values())
    jobs = [(name, "two+last", mend) for name in names for mend in ORDERED]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(runs_of, jobs) if r]
    print("  positions out of 1000 inside a run of 2 / 3 / 4 / 5 words that stands twice in the first 10 000 words")
    for language in ("A", "B"):
        stream = [w for p in voynich_paragraphs(language) for line in p for w in line]
        print(f"   Voynich {language}: " + " / ".join(f"{v:.1f}" for v in covered(stream)))
    plain = [covered([tuple(w) for w in read_text(name) if w]) for name in names]
    summary("plaintexts, all words", plain)
    for mend in ORDERED:
        summary(f"cipher, {mend}", [r[2] for r in rows if r[1] == mend])


def summary(title: str, values: list) -> None:
    print(f"   {title} ({len(values)} texts): 5 % " + " / ".join(f"{sorted(v[k] for v in values)[len(values) // 20]:.1f}" for k in range(4)) + "; median " + " / ".join(f"{statistics.median(v[k] for v in values):.1f}" for k in range(4)) + "; texts with at most 5 positions in runs of 4 (Voynich B 4.8): " + str(sum(v[2] <= 5.0 for v in values)))


def covered(stream: list) -> list[float]:
    stream = stream[:10_000]
    out = []
    for size in (2, 3, 4, 5):
        grams = Counter(tuple(stream[i : i + size]) for i in range(len(stream) - size + 1))
        inside = set()
        for i in range(len(stream) - size + 1):
            if grams[tuple(stream[i : i + size])] > 1:
                inside.update(range(i, i + size))
        out.append(1000 * len(inside) / len(stream))
    return out


def runs_of(job: tuple[str, str, str]) -> tuple | None:
    paragraphs = write(job)
    if paragraphs is None:
        return None
    return job[0], job[2], covered([w for p in paragraphs for line in p for w in line])


def combo() -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = sorted(groups.values())[::STEP]
    jobs = [(name, cipher, mend) for name in names for cipher in ("two+last", "mixed") for mend in COMBO]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    gain = "word-bigram gain (bits)"
    print(f"  {len(names)} texts; facts passed (median, best), word gain at most 0.025, and the watched facts inside the Voynich range")
    for cipher in ("two+last", "mixed"):
        for mend in COMBO:
            mine = [r for r in rows if r[1] == cipher and r[2] == mend]
            best = max(mine, key=lambda r: r[3])
            inside = "  ".join(f"{watched.split(' (')[0][:14]} {sum(next(f for f in FACTS if f.name == watched).low <= r[5][watched] <= next(f for f in FACTS if f.name == watched).high for r in mine)}" for watched in WATCHED)
            print(f"   {cipher:<9}{mend:<44}{statistics.median(r[3] for r in mine):>5} {best[3]:>3} ({best[0][:22]})   gain ok {sum(r[5][gain] <= 0.025 for r in mine):>2}   {inside}")


def bursty() -> None:
    with open("burst_scan.tsv") as handle:
        table = sorted(csv.DictReader(handle, delimiter="\t"), key=lambda row: -float(row["bursts"]))
    source = {row["text"]: float(row["bursts"]) for row in table[:BURSTY]}
    mends = ("+ line end", "+ line end + content 50")
    mends = ("+ line end",)
    jobs = [(name, cipher, mend) for name in source for cipher in ("two+last", "mixed") for mend in mends]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    print(f"  the {BURSTY} texts with the strongest bursts of frequent words; Voynich range of bursts 1.25-2")
    for cipher in ("two+last", "mixed"):
        mend = mends[0]
        print(f"\n   {cipher}, list {mend}: text, bursts in the plaintext -> in the cipher, facts passed, " + ", ".join(WATCHED[1:]))
        mine = sorted((r for r in rows if r[1] == cipher), key=lambda r: -r[3])
        for name, _, _, passed, failed, values in mine:
            print(f"     {name[:44]:<46}{source[name]:.2f} -> {values[WATCHED[0]]:.2f}   {passed:>2}   " + "  ".join(f"{values[f]:.2f}" for f in WATCHED[1:]) + f"   fails: {', '.join(failed)[:90]}")
        print(f"     median passed {statistics.median(r[3] for r in mine)}, bursts kept inside the range in {sum(1.25 <= r[5][WATCHED[0]] <= 2 for r in mine)} of {len(mine)}")


def run(job: tuple[str, str, str]) -> tuple | None:
    name, cipher, mend = job
    paragraphs = write(job)
    if paragraphs is None:
        return None
    context = Context(paragraphs)
    failed = []
    values = {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)
    return name, cipher, mend, len(FACTS) - len(failed), failed, values


def write(job: tuple[str, str, str]) -> list | None:
    name, cipher, mend = job
    drop, glue, line_aware = (MENDS | ORDERED | MARKS | COMBO)[mend]
    strength = float(mend.split("taste ")[1]) if "taste " in mend else TASTE
    rng = random.Random(name + cipher + mend)
    words = [w for w in read_text(name) if w]
    if drop:
        common = {w for w, _ in Counter(words).most_common(drop)}
        words = [w for w in words if w not in common]
    if "marks" in mend:
        numbers = [int(piece) for piece in mend.split(", taste")[0].replace(",", " ").split() if piece.isdigit()]
        order = {w: i for i, (w, _) in enumerate(Counter(words).most_common(numbers[0]))}
        words = [MARK + chr(ord("a") + order[w] % numbers[1]) if w in order else w for w in words]
    words = words[:WORDS]
    if len(words) < OUTPUT:
        return None
    if not mend.startswith("ordered"):
        words = [w for i in range(0, len(words), 300) for w in rng.sample(words[i : i + 300], len(words[i : i + 300]))]

    template = voynich_paragraphs("B")
    parts = Counter()
    endings = Counter()
    for w in (w for p in template for line in p for w in line):
        _, core, ending = split(w)
        parts[core] += 1
        endings[ending] += 1
    cores = [c for c, _ in parts.most_common(60)]
    ends = [e for e, _ in endings.most_common()]

    seen = Counter(words)
    units = [unit for w in words for unit in cut(w, cipher if cipher != "mixed" else "skeleton+vowel" if seen[w] <= RARE else "two+last")]
    left = rank([u[0] for u in units])
    right = rank([u[1] for u in units])
    extra = rank([c for u in units for c in u[2:]])
    lift = boundary_lift(template)
    chosen = [cores[left[u[0]] % len(cores)] + tuple(g for c in u[2:] for g in (cores[extra[c] % len(cores)] or ("e",))) for u in units]

    out: list[Word] = []
    taste = {}
    for i, unit in enumerate(units[:OUTPUT]):
        core = chosen[i]
        position = right[unit[1]]
        if i % SHEET == 0:
            taste = {e: math.exp(rng.gauss(0, strength)) for e in ends}
        last_in_line = line_aware and i % LINE == LINE - 1
        following = chosen[i + 1] if i + 1 < len(chosen) and not last_in_line else ()
        start = split_prefix(following)[1][:1] or ("^",)
        options = [ends[(position % CLASSES) + CLASSES * k] for k in range(CHOICES) if (position % CLASSES) + CLASSES * k < len(ends)]
        weights = [taste[e] * lift.get(((e or core or ("o",))[-1], start[0]), 0.2) ** BETA for e in options]
        word = core + rng.choices(options, weights=weights)[0]
        out.append(word if word else ("o",))

    prefixes = prefix_table(template)
    lines = []
    for i in range(0, len(out), LINE):
        line = []
        for word in out[i : i + LINE]:
            if line and glue and rng.random() < glue:
                line[-1] = line[-1] + word
            else:
                line.append(word)
        lines.append(prefixed(line, prefixes, rng))
    return [lines[i : i + 8] for i in range(0, len(lines), 8)]


if __name__ == "__main__":
    main()
