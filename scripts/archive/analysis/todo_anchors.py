"""
Deferred questions about anchors (plants, real texts, repeated runs, the scribe's recipe), one function each.

The base form of a word: free variants merged (t>k, f>p, sh>ch, cth>ckh, cfh>cph), the ornate gallows of the
first word of a paragraph and a line letter before qo- cut off, the beginning (qo, o, q, d, y, s) cut off;
the core is the base form without its ending (word_parts.split).

plants   1. Herbal pages with a plant identification (plants/identifications.tsv: high, medium, low, none).
            Per page: base forms found on no other page of the manuscript, those of them written twice or
            more, and forms written 3+ times with at least half of all their occurrences on this page. Classes
            compared inside hand 1 (labels permuted). Nulls: words dealt anew among the herbal pages of the
            same sheet, and of the same hand. Planted into the dealt text: for every page an entry of
            Egerton 747 is drawn, and when its name is exclusive to that entry a new word is written on the
            page as many times as the name stands there (so most pages get nothing, as in a real herbal).
            Control: Egerton 747 (Circa instans) and Macer cut into entries, heading removed, 90 words:
            is the name among the forms exclusive to its entry? Second part: do two pages with the same
            genus share rare base forms (on 2 to 5 herbal pages) more than pairs of pages matched by hand
            and by same/other sheet; the same for Egerton entries whose heading starts with the same word.
bursts   2. burst_scan.tsv joined with lm_scan.tsv: texts with bursts and ending climate in the Voynich
            range, their word gain, the ten nearest to Voynich on the three numbers. Voynich groups measured
            with the procedure of lm_scan.py; the three nearest texts also with their words shuffled.
runs     3. Hand 2 after order_beyond_seam.respace and merge: every run of 4, 5 and 6 words that occurs
            twice, with places. Positions per 1000 inside such runs against: words shuffled in the line, in
            the line among places with the same first and last glyph, in the page among such places, in the
            page, in the whole text; gen_e (templates: B, hand 2) after the same treatment; period texts.
            Planted: a few four-word phrases copied into the line-shuffled text.
recipe   4. gen_e on the paragraphs of A (its tables are counted from the template it is given), settings of
            B and settings tuned for A on one seed, other seeds scored: how many of the 21 facts fall within
            20 % of the value of real A. The same for B against B (whole, and cut to the size of A).
            Yardsticks: the two halves of the real text against the whole, and its words shuffled.
grid     Tuning of the settings for A (seed 101); not part of the default run.

Writes todo_anchors.tsv (plants: exclusive repeated and striking forms of the herbal pages; runs: repeated runs of hand 2).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_anchors.py [plants|bursts|runs|recipe|grid]
"""

from __future__ import annotations

import re
import csv
import sys
import gen_e
import random
import itertools
import statistics
import unicodedata
from facts import FACTS
from facts import score
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from variants import merge
from repeats import covered
from label_pages import read
from word_parts import split
from lm_gain import evaluate
from q_marker import tokenize
from q_marker import PAGE_VAR
from lm_gain import read_text
from collections import Counter
from pages import voynich_pages
from q_marker import PAGE_HEADER
from lm_gain import letter_class
from multiprocessing import Pool
from variants import FREE_VARIANTS
from collections import defaultdict
from order_beyond_seam import respace
from order_beyond_seam import seam_shuffle
from order_beyond_seam import merge as fold

MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
LINE_LETTERS = ("y", "d", "s", "o")
ENTRY = 90
SHUFFLES = 200
RARE = (2, 5)
SIZE = 10_000
RUNS = (4, 5, 6)
WORKERS = 3
VOYNICH_RANGE = {"bursts": (1.25, 2.0), "ending climate": (70.0, 200.0)}
GAIN_LIMIT = 0.025
SHOWN = 25
LEAN = 9.5
VOYNICH_GAIN = 0.005
HERBALS = {"latin_herbarium_egerton747": r"^DE ([A-Z ]+)$", "latin_macer_floridus": r"^[IVXLC]+\. (.+)\.$"}
BEST_A = (0.10, 0.012, 0.5, 0.35, 0.12, 0.3)
STOCK_A = 150
STOCK_B = gen_e.STOCK
GRID_A = {"echo": (0.05, 0.10), "glue": (0.012, 0.04), "reuse": (0.05, 0.12), "fresh": (0.12, 0.3, 0.5), "stock": (60, 150)}
OUTPUT = Path("todo_anchors.tsv")

Word = tuple[str, ...]


def main() -> None:
    wanted = sys.argv[1:] or ["plants", "bursts", "runs", "recipe"]
    rows = []
    for name in wanted:
        print(f"\n=== {name}", flush=True)
        rows += globals()[name](random.Random(len(name) * 101)) or []
    if rows and not sys.argv[1:]:
        OUTPUT.write_text("question\twhere\titem\tcount\tdetail\n" + "".join("\t".join(map(str, row)) + "\n" for row in rows))


def plants(rng: random.Random) -> list[tuple]:
    pages = read()
    starts = paragraph_starts()
    best, genera = identifications()
    herbal = [p for p in pages.values() if p.section == "H" and any(l.kind.startswith("P") and l.words for l in p.lines)]
    chosen = {p.name for p in herbal}
    rows = []
    for label, pick in (("base form", 0), ("core", 1)):
        docs, raw, outside = {}, defaultdict(lambda: defaultdict(Counter)), Counter()
        for page in pages.values():
            for line in page.lines:
                for position, word in enumerate(line.words):
                    form = base(word, position == 0, position == 0 and line.locus in starts)[pick]
                    if not form:
                        continue
                    if page.name in chosen and line.kind.startswith("P"):
                        docs.setdefault(page.name, []).append(form)
                        raw[page.name][form]["".join(word)] += 1
                    else:
                        outside[form] += 1
        names = [p.name for p in herbal]
        hand = {p.name: p.hand for p in herbal}
        sheet = {p.name: p.sheet for p in herbal}
        grade = {name: best.get(name, (0, "", "none"))[2] for name in names}
        found = exclusive([docs[n] for n in names], outside)
        per_page = dict(zip(names, found))
        print(f"\n  {label}: {len(names)} herbal pages, {sum(map(len, docs.values()))} words, median {statistics.median(map(len, docs.values())):.0f} per page")
        print(f"  {'':<26}{'pages':>6}{'words':>7}{'exclusive / 100 words':>23}{'exclusive, 2+ times / page':>28}{'3+ times, half of all here / page':>40}")
        groups = [("all", names)] + [(f"hand 1, {g}", [n for n in names if hand[n] == "1" and grade[n] == g]) for g in ("high", "medium", "low", "none")] + [(f"hand {h}", [n for n in names if hand[n] == h]) for h in ("2", "3", "5")]
        for title, members in groups:
            if members:
                print(f"  {title:<26}{len(members):>6}{statistics.fmean(len(docs[n]) for n in members):>7.0f}" + "".join(f"{v:>{w}.2f}" for v, w in zip(summary([per_page[n] for n in members], [docs[n] for n in members]), (23, 28, 40))))

        first = [n for n in names if hand[n] == "1"]
        sure = [n for n in first if grade[n] in ("high", "medium")]
        for k, title in ((0, "exclusive / 100 words"), (1, "exclusive, 2+ times / page")):
            value = lambda chosen: summary([per_page[n] for n in chosen], [docs[n] for n in chosen])[k]
            observed = value(sure) - value([n for n in first if n not in sure])
            null = []
            for _ in range(1000):
                drawn = set(rng.sample(first, len(sure)))
                null.append(value(list(drawn)) - value([n for n in first if n not in drawn]))
            print(f"  hand 1, high+medium minus low+none, {title}: {observed:+.2f}, labels permuted p = {sum(abs(x) >= abs(observed) for x in null) / len(null):.3f}")

        counts = name_counts(pick)
        real = summary(found, [docs[n] for n in names])
        for title, key in (("same sheet", sheet), ("same hand", hand)):
            dealt, planted = [], []
            for _ in range(SHUFFLES):
                text = deal(docs, key, rng)
                dealt.append(summary(exclusive([text[n] for n in names], outside), [text[n] for n in names]))
                with_names = {n: plant(text[n], ("name", n), rng.choice(counts), rng) for n in names}
                planted.append(summary(exclusive([with_names[n] for n in names], outside), [with_names[n] for n in names]))
            for k, measure in ((0, "exclusive / 100 words"), (1, "exclusive, 2+ times / page"), (2, "3+ times, half of all here / page")):
                mean, sd = statistics.fmean(d[k] for d in dealt), statistics.stdev(d[k] for d in dealt)
                seen = statistics.fmean(p[k] for p in planted)
                print(f"  dealt anew inside the {title}: {measure:<40} written {real[k]:.2f}, dealt {mean:.2f} ± {sd:.2f} (z {(real[k] - mean) / sd:+.1f}), dealt + names as in Egerton {seen:.2f} (z {(seen - mean) / sd:+.1f})")

        power = 0
        for _ in range(100):
            text = deal(docs, sheet, rng)
            text = {n: plant(text[n], ("name", n), rng.choice(counts), rng) if n in sure else text[n] for n in names}
            twice = dict(zip(names, (len(f[1]) for f in exclusive([text[n] for n in names], outside))))
            observed = statistics.fmean(twice[n] for n in sure) - statistics.fmean(twice[n] for n in first if n not in sure)
            null = []
            for _ in range(200):
                drawn = set(rng.sample(first, len(sure)))
                null.append(statistics.fmean(twice[n] for n in drawn) - statistics.fmean(twice[n] for n in first if n not in drawn))
            power += sum(x >= observed for x in null) / len(null) < 0.05
        print(f"  names planted only on the {len(sure)} high+medium pages of hand 1: the class difference is found (p < 0.05) in {power} of 100 plantings")

        if pick == 0:
            for name in names:
                once, twice, striking = per_page[name]
                for form in sorted(set(twice) | set(striking)):
                    here = sum(raw[name][form].values())
                    elsewhere = outside[form] + sum(docs[n].count(form) for n in names if n != name)
                    plant_name = best[name][1] if name in best else "-"
                    rows.append(("plants", name, "".join(form), here, f"hand {hand[name]}; {grade[name]}; {plant_name}; elsewhere {elsewhere}; written " + " ".join(f"{w}×{c}" for w, c in raw[name][form].most_common())))
            print("  every herbal page: forms exclusive and written twice, or 3+ times with half of all here:")
            for _, name, form, here, detail in rows:
                print(f"    {name:<7}{form:<12}{here:>2}×  {detail}")
            marked = Counter(grade[row[1]] for row in rows)
            print("  such forms per page by class: " + ", ".join(f"{g} {marked[g] / sum(grade[n] == g for n in names):.2f} ({marked[g]} on {sum(grade[n] == g for n in names)} pages)" for g in ("high", "medium", "low", "none")))
        pairs_test(names, docs, hand, sheet, genera, best, rng, label)

    for stem, pattern in HERBALS.items():
        herbal_control(stem, pattern, rng)
    return rows


def base(word: Word, line_start: bool, paragraph_start: bool) -> tuple[Word, Word]:
    word = tuple(MERGE.get(g, g) for g in word)
    if paragraph_start and len(word) > 2 and word[0] in ("p", "k"):
        word = word[1:]
    elif line_start and len(word) > 3 and word[0] in LINE_LETTERS and word[1:3] == ("q", "o"):
        word = word[1:]
    _, core, ending = split(word)
    return core + ending, core


def paragraph_starts() -> set[str]:
    found = set()
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        locus = LOCUS.match(raw)
        if locus and locus.group(4) == "P" and ("<%>" in locus.group(6) or locus.group(3) in "@*"):
            found.add(f"{locus.group(1)}.{locus.group(2)}")
    return found


def identifications() -> tuple[dict[str, tuple[int, str, str]], dict[str, dict[str, int]]]:
    best, genera = {}, defaultdict(dict)
    with open("plants/identifications.tsv") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            agreement = int(row["agreement"])
            if row["folio"] not in best or agreement > best[row["folio"]][0]:
                best[row["folio"]] = (agreement, row["plant_latin"], row["confidence"])
            genus = row["plant_latin"].split()[0].lower()
            genera[genus][row["folio"]] = max(agreement, genera[genus].get(row["folio"], 0))
    return best, genera


def exclusive(docs: list[list], outside: Counter) -> list[tuple[list, list, list]]:
    """
    Per document: forms found nowhere else, those of them written twice or more, and forms written 3+ times with half of all their occurrences here.
    """
    total = Counter(outside)
    for doc in docs:
        total.update(doc)
    out = []
    for doc in docs:
        counts = Counter(doc)
        once = [f for f, c in counts.items() if total[f] == c]
        out.append((once, [f for f in once if counts[f] >= 2], [f for f, c in counts.items() if c >= 3 and 2 * c >= total[f]]))
    return out


def summary(found: list[tuple[list, list, list]], docs: list[list]) -> tuple[float, float, float]:
    return 100 * sum(len(f[0]) for f in found) / sum(map(len, docs)), statistics.fmean(len(f[1]) for f in found), statistics.fmean(len(f[2]) for f in found)


def deal(docs: dict[str, list], key: dict[str, str], rng: random.Random) -> dict[str, list]:
    pools = defaultdict(list)
    for name, doc in docs.items():
        pools[key[name]] += doc
    for pool in pools.values():
        rng.shuffle(pool)
    return {name: [pools[key[name]].pop() for _ in doc] for name, doc in docs.items()}


def plant(doc: list, form: tuple, times: int, rng: random.Random) -> list:
    doc = list(doc)
    for place in rng.sample(range(len(doc)), min(times, len(doc))):
        doc[place] = form
    return doc


def pairs_test(names: list[str], docs: dict, hand: dict, sheet: dict, genera: dict, best: dict, rng: random.Random, label: str) -> None:
    spread = Counter(f for n in names for f in set(docs[n]))
    rare = {n: {f for f in set(docs[n]) if RARE[0] <= spread[f] <= RARE[1]} for n in names}
    kind = lambda a, b: (tuple(sorted((hand[a], hand[b]))), sheet[a] == sheet[b])
    by_kind = defaultdict(list)
    for a, b in itertools.combinations(names, 2):
        by_kind[kind(a, b)].append(len(rare[a] & rare[b]))
    same = [v for (_, together), values in by_kind.items() if together for v in values]
    other = [v for (hands, together), values in by_kind.items() if not together and hands[0] == hands[1] for v in values]
    print(f"  shared rare forms ({label}, on {RARE[0]}–{RARE[1]} herbal pages): two pages of one sheet {statistics.fmean(same):.2f} (share with any {sum(v > 0 for v in same) / len(same):.0%}; {len(same)} pairs), same hand and another sheet {statistics.fmean(other):.2f} ({sum(v > 0 for v in other) / len(other):.0%}; {len(other)} pairs)")
    for title, least in (("same genus, any certainty", 1), ("same genus, both proposals with 2+ sources", 2)):
        pairs = [(a, b) for pages in genera.values() for a, b in itertools.combinations(sorted(p for p, agreement in pages.items() if p in rare and agreement >= least), 2)]
        if not pairs:
            print(f"  {title}: no pairs")
            continue
        observed = statistics.fmean(len(rare[a] & rare[b]) for a, b in pairs)
        null = sorted(statistics.fmean(rng.choice(by_kind[kind(a, b)]) for a, b in pairs) for _ in range(2000))
        needed = (null[int(0.95 * len(null))] - statistics.fmean(null)) * len(pairs)
        print(f"  {title}: {len(pairs)} pairs ({sum(sheet[a] == sheet[b] for a, b in pairs)} on one sheet), shared rare forms {observed:.2f}, matched pairs {statistics.fmean(null):.2f} ± {statistics.stdev(null):.2f}, p = {sum(x >= observed for x in null) / len(null):.3f}; a shared name in {needed:.1f} of the pairs ({needed / len(pairs):.0%}) would be enough for p < 0.05")


def plain(text: str) -> list[str]:
    text = unicodedata.normalize("NFD", text.lower())
    return re.findall(r"[^\W\d_]+", "".join(c for c in text if not unicodedata.combining(c)))


def entries(stem: str, pattern: str) -> list[tuple[str, list[str]]]:
    """
    Entries of a real herbal: (first word of the heading, the first ENTRY words of the body); entries shorter than half of that are left out.
    """
    out, heading, body = [], None, []
    for raw in Path(f"period/{stem}.txt").read_text().splitlines() + ["DE END", "I. END."]:
        found = re.match(pattern, raw.strip())
        if found:
            if heading and len(body) >= ENTRY // 2:
                out.append((heading, body[:ENTRY]))
            words = plain(found.group(1))
            heading, body = (words[0] if words else None), []
        else:
            body += plain(raw)
    return out


def name_counts(pick: int) -> list[int]:
    """
    For every Egerton entry: how many times the name (its first four letters; for the core measure its first three) stands in the body, or 0 when it stands in another entry too.
    """
    size = 4 - pick
    found = entries("latin_herbarium_egerton747", HERBALS["latin_herbarium_egerton747"])
    docs = [[w[:size] for w in body] for _, body in found]
    return [doc.count(name[:size]) if name[:size] in once else 0 for (name, _), doc, (once, _, _) in zip(found, docs, exclusive(docs, Counter()))]


def herbal_control(stem: str, pattern: str, rng: random.Random) -> None:
    found = entries(stem, pattern)
    print(f"\n  {stem}: {len(found)} entries of {ENTRY // 2}–{ENTRY} words, heading removed")
    for label, form in (("whole word", lambda w: w), ("first four letters", lambda w: w[:4])):
        docs = [[form(w) for w in body] for _, body in found]
        names = [form(name) for name, _ in found]
        result = exclusive(docs, Counter())
        times = [doc.count(name) for doc, name in zip(docs, names)]
        present = sum(t > 0 for t in times)
        alone = sum(name in r[0] for name, r in zip(names, result))
        twice = sum(name in r[1] for name, r in zip(names, result))
        striking = sum(name in r[2] for name, r in zip(names, result))
        chance = statistics.fmean(len(r[1]) / max(len(set(doc)), 1) for r, doc in zip(result, docs))
        real = summary(result, docs)
        dealt = []
        for _ in range(40):
            pool = [w for doc in docs for w in doc]
            rng.shuffle(pool)
            source = iter(pool)
            mixed = [[next(source) for _ in doc] for doc in docs]
            dealt.append(summary(exclusive(mixed, Counter()), mixed))
        print(f"    {label}: name in the body {present / len(found):.0%} (median {statistics.median(times):.0f}×, mean {statistics.fmean(times):.1f}×); name exclusive to its entry {alone / len(found):.0%}; exclusive and 2+ times {twice / len(found):.0%}; 3+ times with half of all here {striking / len(found):.0%}; a random form of the entry is exclusive and repeated {chance:.1%}")
        print(f"    {label}: exclusive / 100 words {real[0]:.2f} (dealt {statistics.fmean(d[0] for d in dealt):.2f}); exclusive, 2+ times / entry {real[1]:.2f} (dealt {statistics.fmean(d[1] for d in dealt):.2f} ± {statistics.stdev(d[1] for d in dealt):.2f}); 3+ times, half of all here / entry {real[2]:.2f} (dealt {statistics.fmean(d[2] for d in dealt):.2f})")
        if label == "first four letters":
            spread = Counter(f for doc in docs for f in set(doc))
            rare = [{f for f in set(doc) if RARE[0] <= spread[f] <= RARE[1]} for doc in docs]
            groups = defaultdict(list)
            for index, (name, _) in enumerate(found):
                groups[name].append(index)
            pairs = [(a, b) for members in groups.values() for a, b in itertools.combinations(members, 2)]
            if pairs:
                observed = statistics.fmean(len(rare[a] & rare[b]) for a, b in pairs)
                null = [statistics.fmean(len(rare[a] & rare[b]) for a, b in (rng.sample(range(len(docs)), 2) for _ in pairs)) for _ in range(1000)]
                print(f"    entries whose heading starts with the same word: {len(pairs)} pairs, shared rare forms {observed:.2f}, random pairs of entries {statistics.fmean(null):.2f} ± {statistics.stdev(null):.2f}, p = {sum(x >= observed for x in null) / len(null):.3f}")


def bursts(rng: random.Random) -> None:
    with open("burst_scan.tsv") as handle:
        scan = {row["text"]: row for row in csv.DictReader(handle, delimiter="\t")}
    with open("lm_scan.tsv") as handle:
        gains = {row["text"]: row for row in csv.DictReader(handle, delimiter="\t")}
    voynich = {name: row for name, row in scan.items() if name.startswith("Voynich")}
    table = [(name, float(scan[name]["bursts"]), float(scan[name]["ending climate"]), float(gains[name]["word_gain"]), float(gains[name]["unigram"])) for name in scan if name in gains]
    print(f"  {len(table)} texts in both tables, {len({name.split('_')[0] for name, *_ in table})} language groups")

    pages = voynich_pages()
    print("  Voynich groups with the procedure of lm_scan.py (lines of 10 words, class = first and last letter):")
    for name, row in voynich.items():
        section, language, hand = name.split()[1].split("/")
        words = ["".join(w) for p in pages if (p.section, p.language, p.hand) == (section, language, hand) for w in p.words]
        gain, unigram = word_gain(words)
        print(f"    {name:<16} bursts {float(row['bursts']):.2f}  ending climate {float(row['ending climate']):6.1f}  word gain {gain:.3f}  unigram {unigram:.2f} bits  ({len(words)} words)")

    inside = lambda value, limits: limits[0] <= value <= limits[1]
    bursty = [r for r in table if inside(r[1], VOYNICH_RANGE["bursts"])]
    climate = [r for r in table if inside(r[2], VOYNICH_RANGE["ending climate"])]
    both = [r for r in bursty if r in climate]
    low = [r for r in table if r[3] <= GAIN_LIMIT]
    print(f"  bursts in {VOYNICH_RANGE['bursts']}: {len(bursty)} texts; ending climate in {VOYNICH_RANGE['ending climate']}: {len(climate)}; both: {len(both)}; word gain <= {GAIN_LIMIT}: {len(low)}; all three: {sum(r[3] <= GAIN_LIMIT for r in both)}")
    print(f"  word gain of the {len(both)} texts with both: minimum {min(r[3] for r in both):.3f}, median {statistics.median(r[3] for r in both):.3f}, maximum {max(r[3] for r in both):.3f}; all texts: median {statistics.median(r[3] for r in table):.3f}")
    lean = sorted((r for r in table if r[4] <= LEAN), key=lambda r: r[3])
    print(f"  texts with unigram entropy <= {LEAN} bits (Voynich groups 8.0–9.3): {len(lean)}; their word gain: minimum {lean[0][3]:.3f} ({lean[0][0]}), 5 % {lean[len(lean) // 20][3]:.3f}, median {statistics.median(r[3] for r in lean):.3f}; lowest: " + "; ".join(f"{r[0][:40]} {r[3]:.3f} (bursts {r[1]:.2f}, climate {r[2]:.0f})" for r in lean[:6]))
    rich = [r for r in table if r[3] <= 0.08]
    print(f"  texts with word gain <= 0.08: {len(rich)}; their unigram entropy: minimum {min(r[4] for r in rich):.2f}, median {statistics.median(r[4] for r in rich):.2f} (all texts: median {statistics.median(r[4] for r in table):.2f})")
    print("  groups of the texts with both: " + ", ".join(f"{g} {c}" for g, c in Counter(r[0].split("_")[0] for r in both).most_common()))
    print(f"  {'texts with bursts and climate in range, lowest word gain':<66}{'bursts':>8}{'climate':>9}{'gain':>7}{'unigram':>9}")
    for name, burst, weather, gain, unigram in sorted(both, key=lambda r: r[3])[:SHOWN]:
        print(f"    {name[:62]:<64}{burst:>8.2f}{weather:>9.1f}{gain:>7.3f}{unigram:>9.2f}")
    print("  texts with word gain <= 0.05: " + "; ".join(f"{name[:44]} gain {gain:.3f} bursts {burst:.2f} climate {weather:.0f} unigram {unigram:.1f}" for name, burst, weather, gain, unigram in sorted(table, key=lambda r: r[3]) if gain <= 0.05))

    centre = (statistics.fmean(float(r["bursts"]) for r in voynich.values()), statistics.fmean(float(r["ending climate"]) for r in voynich.values()), VOYNICH_GAIN)
    scale = [statistics.stdev(r[k] for r in table) for k in (1, 2, 3)]
    distance = lambda r: sum(((r[k + 1] - centre[k]) / scale[k]) ** 2 for k in range(3)) ** 0.5
    print(f"  nearest to Voynich ({centre[0]:.2f}, {centre[1]:.0f}, {centre[2]}), distance in standard deviations of the texts ({scale[0]:.2f}, {scale[1]:.1f}, {scale[2]:.3f}):")
    print(f"    {'':<64}{'bursts':>8}{'climate':>9}{'gain':>7}{'unigram':>9}{'distance':>10}{'gain, words shuffled':>22}")
    for number, row in enumerate(sorted(table, key=distance)[:10]):
        words = read_text(row[0])[:24_000] if number < 3 and Path(f"period/{row[0]}.txt").exists() else []
        mixed = f"{word_gain(rng.sample(words, len(words)))[0]:.3f}" if words else ""
        print(f"    {row[0][:62]:<64}{row[1]:>8.2f}{row[2]:>9.1f}{row[3]:>7.3f}{row[4]:>9.2f}{distance(row):>10.2f}{mixed:>22}")


def word_gain(words: list[str]) -> tuple[float, float]:
    lines = [words[i : i + 10] for i in range(0, min(len(words), 24_000), 10)]
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    unigram, class_bigram, word_bigram = evaluate(train, test, letter_class)
    return class_bigram - word_bigram, unigram


def runs(rng: random.Random) -> list[tuple]:
    rows = []
    for hand in ("2", "1", "3"):
        pages = hand_pages(hand)
        text = [[[fold(w) for w in line] for line in page] for page in respace([[words for _, words in page] for page in pages])]
        loci = [locus for page in pages for locus, _ in page]
        lines = [line for page in text for line in page]
        flat = [("".join(w), locus) for line, locus in zip(lines, loci) for w in line]
        words = [w for w, _ in flat]
        cut = cut_pages(text)
        first = ["".join(w) for page in cut for line in page for w in line]
        top = [w for w, _ in Counter(words).most_common(6)]
        print(f"\n  hand {hand}: {len(words)} words after respace and merge; six most common: " + ", ".join(f"{w} {words.count(w)}" for w in top) + f" ({sum(words.count(w) for w in top) / len(words):.1%} of the text)")
        print(f"  {'positions per 1000 inside a repeated run':<58}" + "".join(f"{str(n) + ' words':>16}" for n in RUNS))
        print(f"  {'as written, first ' + str(len(first)) + ' words':<58}" + "".join(f"{covered(first, n):>16.1f}" for n in RUNS))
        print(f"  {'as written, whole hand':<58}" + "".join(f"{covered(words, n):>16.1f}" for n in RUNS))
        controls = {
            "shuffled in the line": lambda: [[rng.sample(line, len(line)) for line in page] for page in cut],
            "in the line, first and last glyph of each place kept": lambda: [seam_shuffle([[line]], rng)[0] for line in page_lines(cut)],
            "in the page, first and last glyph of each place kept": lambda: seam_shuffle(cut, rng),
            "shuffled in the page": lambda: [regroup(page, rng) for page in cut],
            "shuffled in the whole text": lambda: [regroup([line for page in cut for line in page], rng)],
        }
        written = [covered(first, n) for n in RUNS]
        for label, make in controls.items():
            values = [[covered(["".join(w) for page in mixed for line in page for w in line], n) for n in RUNS] for mixed in (make() for _ in range(20))]
            cells = ""
            for k in range(len(RUNS)):
                column = [v[k] for v in values]
                sd = statistics.stdev(column)
                cells += f"{statistics.fmean(column):>7.1f} ±{sd:>4.1f} {'z' + format((written[k] - statistics.fmean(column)) / sd, '+.0f') if sd else '':>5}"
            print(f"  {label:<58}{cells}")
        if hand != "2":
            continue

        moved = sum(a != b for page in cut for line in page for a, b in zip(line, seam_shuffle([[line]], rng)[0][0]))
        in_page = sum(a != b for page, mixed in zip(cut, seam_shuffle(cut, rng)) for old, new in zip(page, mixed) for a, b in zip(old, new))
        print(f"  (with first and last glyph kept, {moved / len(first):.1%} of the places get another word inside the line and {in_page / len(first):.1%} inside the page)")
        values = []
        for _ in range(20):
            mixed = [w for page in cut for line in page for w in rng.sample(line, len(line))]
            pool = [w for w, c in Counter(mixed).items() if 20 <= c <= 80]
            for _ in range(5):
                phrase = rng.sample(pool, 4)
                for place in rng.sample(range(0, len(mixed) - 4, 4), 2):
                    mixed[place : place + 4] = phrase
            values.append([covered(["".join(w) for w in mixed], n) for n in RUNS])
        print(f"  {'line-shuffled + 5 phrases of 4 words written twice':<58}" + "".join(f"{statistics.fmean(v[k] for v in values):>7.1f} ±{statistics.stdev(v[k] for v in values):>4.1f}      " for k in range(len(RUNS))))

        for n in RUNS[::-1]:
            places = defaultdict(list)
            for i in range(len(words) - n + 1):
                places[tuple(words[i : i + n])].append(i)
            repeated = {run: where for run, where in places.items() if len(where) > 1}
            inside = [w for run, where in repeated.items() for w in run for _ in where]
            print(f"\n  hand 2, whole: {len(repeated)} different runs of {n} words written twice or more ({sum(map(len, repeated.values()))} places); words in them from the six most common: {sum(w in top for w in inside) / max(len(inside), 1):.0%}; runs made only of the six: {sum(all(w in top for w in run) for run in repeated)}")
            for run, where in sorted(repeated.items(), key=lambda item: (-len(item[1]), item[1][0])):
                spots = ", ".join(flat[i][1] + ("→" + flat[i + n - 1][1].split(".")[1] if flat[i + n - 1][1] != flat[i][1] else "") for i in where)
                print(f"    {len(where)}×  {' '.join(run):<44}{spots}")
                rows.append(("runs", spots, " ".join(run), len(where), f"{n} words; {sum(w in top for w in run)} of them among the six most common"))
        inside = Counter()
        for i in range(len(words) - 3):
            if len(places_of(words, 4)[tuple(words[i : i + 4])]) > 1:
                inside.update(range(i, i + 4))
        share = Counter(words[i] for i in inside)
        print("  words inside repeated runs of 4: " + ", ".join(f"{w} {c}" for w, c in share.most_common(14)) + f"; {len(share)} different words")
        by_page = Counter(flat[i][1].split(".")[0] for i in inside)
        print("  pages with most positions inside repeated runs of 4: " + ", ".join(f"{p} {c}" for p, c in by_page.most_common(12)))

        for label, template in (("B", paragraphs(language="B")), ("hand 2", paragraphs(hand="2"))):
            made = []
            for seed in (101, 7, 8, 9, 10):
                fake = gen_e.generate(template, random.Random(seed), *gen_e.BEST)
                fake = [[fold(w) for w in line] for line in respace([[line for p in fake for line in p if len(line) >= 2]])[0]]
                taken = cut_pages([fake[i : i + 40] for i in range(0, len(fake), 40)])
                sample = ["".join(w) for page in taken for line in page for w in line]
                mixed = ["".join(w) for page in taken for line in page for w in rng.sample(line, len(line))]
                common = {w for w, _ in Counter(sample).most_common(6)}
                made.append([covered(sample, n) for n in RUNS] + [covered(mixed, 4), sum(sample.count(w) for w in common) / len(sample)])
            print(f"  gen_e, template {label}, 5 seeds, first {SIZE} words: " + " / ".join(f"{statistics.fmean(m[k] for m in made):.1f} ± {statistics.stdev(m[k] for m in made):.1f}" for k in range(3)) + f"; its lines shuffled, runs of 4: {statistics.fmean(m[3] for m in made):.1f}; its six most common words cover {statistics.fmean(m[4] for m in made):.1%}")

    with Pool(WORKERS) as pool:
        texts = [r for r in pool.imap_unordered(scan_runs, sorted(Path("period").glob("*.txt")), chunksize=8) if r]
    print(f"\n  {len(texts)} period texts ({len({name.split('_')[0] for name, *_ in texts})} language groups), first {SIZE} words, lines of 9 words, pages of 150")
    titles = ("runs of 4", "runs of 5", "runs of 6", "runs of 4, line shuffled", "runs of 4, page with first and last letter kept", "written / seam kept", "words in repeated runs of 4 from the six most common", "six most common words, share of text")
    for k, title in enumerate(titles, 1):
        column = sorted(r[k] for r in texts)
        print(f"    {title:<54} minimum {column[0]:.2f}, 5 % {column[len(column) // 20]:.2f}, median {statistics.median(column):.2f}, 95 % {column[-len(column) // 20]:.2f}, maximum {column[-1]:.2f}")
    return rows


def places_of(words: list[str], n: int, cache: dict = {}) -> dict:
    key = (id(words), n)
    if key not in cache:
        found = defaultdict(list)
        for i in range(len(words) - n + 1):
            found[tuple(words[i : i + n])].append(i)
        cache[key] = found
    return cache[key]


def hand_pages(hand: str) -> list[list[tuple[str, list[Word]]]]:
    """
    Paragraph lines of one hand with their loci, read as order_beyond_seam.voynich reads them.
    """
    pages, current = [], None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            current = dict(PAGE_VAR.findall(header.group(2))).get("H")
            if current == hand:
                pages.append([])
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or current != hand:
            continue
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(locus.group(6)) if "?" not in w]
        words = [w for w in words if w]
        if len(words) >= 2:
            pages[-1].append((f"{locus.group(1)}.{locus.group(2)}", words))
    return [p for p in pages if p]


def paragraphs(language: str | None = None, hand: str | None = None) -> list[list[list[Word]]]:
    """
    lines.voynich_paragraphs, with the choice of pages by hand as well as by language.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    out, chosen, opened = [], False, False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            values = dict(PAGE_VAR.findall(header.group(2)))
            chosen = (language is None or values.get("L") == language) and (hand is None or values.get("H") == hand)
            opened = False
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or not chosen:
            continue
        text = locus.group(6)
        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(text) if "?" not in w]
        if "<%>" in text or locus.group(3) in "@*" or not opened:
            out.append([])
            opened = True
        if words:
            out[-1].append(words)
        if "<$>" in text:
            opened = False
    return [p for p in out if p]


def cut_pages(pages: list) -> list:
    out, count = [], 0
    for page in pages:
        if count >= SIZE:
            break
        out.append(page)
        count += sum(map(len, page))
    return out


def page_lines(pages: list) -> list:
    return [line for page in pages for line in page]


def regroup(lines: list, rng: random.Random) -> list:
    pool = [w for line in lines for w in line]
    rng.shuffle(pool)
    source = iter(pool)
    return [[next(source) for _ in line] for line in lines]


def scan_runs(path: Path) -> tuple | None:
    words = plain(path.read_text()[: 60 * SIZE])
    if len(words) < SIZE:
        words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    words = words[:SIZE]
    rng = random.Random(path.stem)
    pages = [[[tuple(w) for w in words[i : i + 9]] for i in range(start, min(start + 150, len(words)), 9)] for start in range(0, len(words), 150)]
    line = statistics.fmean(covered([w for page in pages for l in page for w in rng.sample(l, len(l))], 4) for _ in range(3))
    seam = statistics.fmean(covered([w for page in seam_shuffle(pages, rng) for l in page for w in l], 4) for _ in range(3))
    top = {w for w, _ in Counter(words).most_common(6)}
    found = places_of(words, 4, {})
    inside = set()
    for where in found.values():
        if len(where) > 1:
            for i in where:
                inside.update(range(i, i + 4))
    four = covered(words, 4)
    return path.stem, four, covered(words, 5), covered(words, 6), line, seam, four / max(seam, 0.1), sum(words[i] in top for i in inside) / max(len(inside), 1), sum(words.count(w) for w in top) / len(words)


def recipe(rng: random.Random) -> None:
    jobs = []
    for language in ("A", "B", "B cut"):
        jobs += [(language, "real", 0), (language, "first half", 0), (language, "second half", 0), (language, "words shuffled", 0)]
        jobs += [(language, "settings of B", seed) for seed in (7, 8, 9)]
        if language == "A":
            jobs += [(language, "settings tuned for A", seed) for seed in (7, 8, 9)]
    with Pool(WORKERS) as pool:
        results = dict(zip(jobs, pool.map(recipe_job, jobs)))
    for language in ("A", "B", "B cut"):
        reference = results[language, "real", 0]
        print(f"\n  Voynich {language}: facts within 20 % of the real value (out of {len(FACTS)}), and inside the fixed ranges of facts.py (taken from B)")
        kinds = []
        for job in jobs:
            if job[0] == language and job[1] != "real" and job[1] not in kinds:
                kinds.append(job[1])
        for kind in kinds:
            runs_of_kind = [results[job] for job in jobs if job[0] == language and job[1] == kind]
            near = [sum(close(values[name][0], reference[name][0]) for name in reference) for values in runs_of_kind]
            fixed = [sum(ok for _, ok in values.values()) for values in runs_of_kind]
            print(f"    {kind:<24} within 20 %: {' '.join(map(str, near)):<10} in fixed ranges: {' '.join(map(str, fixed))}")
        print(f"    {'real':<24} {'':<23} in fixed ranges: {sum(ok for _, ok in reference.values())}")
        columns = [k for k in kinds if k.startswith("settings")]
        print(f"    {'fact':<34}{'real':>9}{'halves':>18}" + "".join(f"{c:>30}" for c in columns))
        for fact in FACTS:
            value = reference[fact.name][0]
            cells = f"{value:>9.3f}{results[language, 'first half', 0][fact.name][0]:>9.3f}{results[language, 'second half', 0][fact.name][0]:>9.3f}"
            for column in columns:
                made = [results[job][fact.name][0] for job in jobs if job[0] == language and job[1] == column]
                hits = sum(close(m, value) for m in made)
                cells += f"{' '.join(f'{m:.3f}' for m in made) + ' ' + ('ok' if hits == len(made) else str(hits) + '/' + str(len(made))):>30}"
            print(f"    {fact.name:<34}{cells}")


def close(value: float, reference: float) -> bool:
    return abs(value - reference) <= 0.2 * abs(reference)


def template_of(language: str) -> list:
    if language == "A":
        return paragraphs(language="A")
    template = paragraphs(language="B")
    if language == "B":
        return template
    size = sum(len(line) for p in paragraphs(language="A") for line in p)
    out, count = [], 0
    for paragraph in template:
        if count >= size:
            break
        out.append(paragraph)
        count += sum(map(len, paragraph))
    return out


def recipe_job(job: tuple[str, str, int]) -> dict[str, tuple[float, bool]]:
    language, kind, seed = job
    template = template_of(language)
    if kind == "real":
        return score(template)
    if kind == "first half":
        return score(template[: len(template) // 2])
    if kind == "second half":
        return score(template[len(template) // 2 :])
    if kind == "words shuffled":
        pool = [w for p in template for line in p for w in line]
        random.Random(1).shuffle(pool)
        source = iter(pool)
        return score([[[next(source) for _ in line] for line in p] for p in template])
    gen_e.STOCK = STOCK_A if kind == "settings tuned for A" else STOCK_B
    return score(gen_e.generate(template, random.Random(seed), *(BEST_A if kind == "settings tuned for A" else gen_e.BEST)))


def grid(rng: random.Random) -> None:
    configs = list(itertools.product(*GRID_A.values()))
    with Pool(WORKERS) as pool:
        reference = score(paragraphs(language="A"))
        results = pool.map(grid_job, configs)
    for config, values in sorted(zip(configs, results), key=lambda item: -sum(close(item[1][n][0], reference[n][0]) for n in reference)):
        near = sum(close(values[n][0], reference[n][0]) for n in reference)
        print(f"  {dict(zip(GRID_A, config))}  {near}/{len(FACTS)}  misses: " + ", ".join(f"{n} {values[n][0]:.3f} ({reference[n][0]:.3f})" for n in reference if not close(values[n][0], reference[n][0])), flush=True)


def grid_job(config: tuple) -> dict[str, tuple[float, bool]]:
    echo, glue, reuse, fresh, stock = config
    gen_e.STOCK = stock
    return score(gen_e.generate(paragraphs(language="A"), random.Random(101), echo, glue, 0.5, 0.35, reuse, fresh))


if __name__ == "__main__":
    main()
