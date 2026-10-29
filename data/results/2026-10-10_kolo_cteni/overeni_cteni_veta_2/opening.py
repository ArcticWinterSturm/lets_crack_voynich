"""
Check of the role OPENING: 'daiin otey ofchey' as a paragraph opening the book writes twice (f66r.50, which
is known to copy ring 3, and f86v5.7, found by searching).

Questions and measures:
 1. Is it the only three-word paragraph opening that repeats, whatever forms are brought together? Ten merging
    rules of the kinds the reader and the project use, every one of the 1024 subsets: how many openings repeat,
    and which. (The reader's kill: 'if several three-word openings repeat ... the opening is nothing'.)
 2. Chance of the second place. Null: every paragraph keeps its first word, the other words of first lines are
    dealt anew among first lines of the same hand (lengths kept). Counted: paragraphs other than f66r.50 that
    open with the three forms; and how many three-word openings repeat at all.
 3. Do the two lines agree beyond the third word? Words 4 to 9 of f66r.50 against words 4 to 9 of every other
    first line of nine words or more: mean likeness place by place (1 - edit distance over the longer word, on
    glyphs), and the rank of f86v5.7. Planted control: a first line of the book in which one, two or three of
    its words 4 to 9 are replaced by the word of f66r.50 at that place with one sign changed; where it ranks.
 4. Control for the search: the same ring with its words in shuffled order (2000 shuffles): how often do the
    first three words open a paragraph somewhere; every run of three neighbouring words of rings 3 and 1 (marks
    stepped over): where in the book the same three forms stand side by side.
Rules: G tall sign before d dropped on the first word of a paragraph; G2 any leading tall sign of the first
word of a paragraph dropped; Q q before o dropped; E runs of e as one; EDY final edy as ey; KT t as k and
cth as ckh; PF f as p and cfh as cph; N aiin, ain, air, aiir, ar as one sign; SH sh as ch; I runs of i as one;
DY final dy as y. The reader's merging (form() of apply_tables.py) is G on every word, Q, N, E, EDY, KT, PF.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
import random
import itertools
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

RULES = ("G", "G2", "Q", "N", "E", "EDY", "KT", "PF", "SH", "I", "DY")
READER = frozenset(("G", "Q", "N", "E", "EDY", "KT", "PF"))
RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro".split()
RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin".split()
SHUFFLES = 2000
DEALS = 2000
PLANTS = 300


def main() -> None:
    lines, meta = read()
    first = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and meta[locus]["opens"] and len(words) >= 3 and not locus.startswith("f57v.")}
    print(f"paragraph openings of three words or more: {len(first)}")
    print(f"hands: f66r {meta['f66r.50']['hand']}, f86v5 {meta['f86v5.7']['hand']}; language f66r {meta['f66r.50']['language']}, f86v5 {meta['f86v5.7']['language']}")

    print()
    print("== 1. three-word paragraph openings that repeat, under every subset of the merging rules")
    seen_pairs = defaultdict(list)
    counts = Counter()
    with_pair = 0
    subsets = 0
    for size in range(len(RULES) + 1):
        for chosen in itertools.combinations(RULES, size):
            chosen = frozenset(chosen)
            subsets += 1
            again = repeated(first, chosen)
            counts[len(again)] += 1
            has = any({"f66r.50", "f86v5.7"} <= set(loci) for loci in again.values())
            with_pair += has
            for gram, loci in again.items():
                key = tuple(sorted(loci))
                if not seen_pairs[key] or len(chosen) < len(seen_pairs[key][0]):
                    seen_pairs[key] = [chosen, gram]
    print(f"   subsets {subsets}; number of repeated openings -> subsets: {dict(sorted(counts.items()))}")
    print(f"   subsets in which f66r.50 and f86v5.7 open alike: {with_pair}")
    print("   every repeated opening seen under any subset, with the smallest set of rules that makes it:")
    for loci, (chosen, gram) in sorted(seen_pairs.items(), key=lambda item: len(item[1][0])):
        print(f"      {' + '.join(sorted(chosen)) or 'no rule':32s} {' '.join(gram):28s} " + "; ".join(f"{l} ({' '.join(first[l][:3])})" for l in loci))
    print(f"   under the reader's merging: {show(repeated(first, READER), first)}")
    print(f"   under all rules at once:    {show(repeated(first, frozenset(RULES)), first)}")
    every = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and len(words) >= 3 and not locus.startswith("f57v.")}
    for name, chosen in (("the reader's merging", READER), ("all rules at once", frozenset(RULES))):
        again = repeated(every, chosen, meta)
        print(f"   first three words of every line of text ({len(every)} lines), {name}: {len(again)} repeat; lines in them {sum(len(v) for v in again.values())}")
        both = [gram for gram, loci in again.items() if sum(meta[l]["opens"] for l in loci) >= 2]
        print(f"      of them with two or more paragraph openings: {len(both)}")

    print()
    print("== 2. chance of a second paragraph that opens with the three forms")
    target = tuple(form(word, READER, at == 0) for at, word in enumerate(lines["f66r.50"][:3]))
    print(f"   target forms {' '.join(target)}")
    starters = [locus for locus, words in first.items() if form(words[0], READER, True) == target[0]]
    print(f"   paragraphs whose first word has the form {target[0]}: {len(starters)}: " + "; ".join(f"{l} ({' '.join(first[l][:3])})" for l in starters))
    second = sum(form(words[1], READER, False) == target[1] for words in first.values())
    third = sum(form(words[2], READER, False) == target[2] for words in first.values())
    both = sum(form(words[1], READER, False) == target[1] and form(words[2], READER, False) == target[2] for words in first.values())
    print(f"   second word has the form {target[1]}: {second} of {len(first)}; third word the form {target[2]}: {third}; both: {both}")
    by_hand = defaultdict(list)
    for locus in first:
        by_hand[meta[locus]["hand"]].append(locus)
    print(f"   first lines by hand: {{{', '.join(f'{h}: {len(v)}' for h, v in sorted(by_hand.items()))}}}")
    for hand in sorted(by_hand):
        loci = by_hand[hand]
        s = sum(form(first[l][1], READER, False) == target[1] for l in loci)
        t = sum(form(first[l][2], READER, False) == target[2] for l in loci)
        print(f"      hand {hand}: second word {target[1]} {s} of {len(loci)}, third word {target[2]} {t} of {len(loci)}")
    rng = random.Random(11)
    hits = 0
    written = 0
    repeats = Counter()
    for _ in range(DEALS):
        dealt = deal(first, by_hand, rng)
        found = [locus for locus, words in dealt.items() if locus != "f66r.50" and tuple(form(w, READER, at == 0) for at, w in enumerate(words[:3])) == target]
        hits += bool(found)
        written += any(dealt[locus][0] == "pdaiin" for locus in found)
        repeats[len(repeated(dealt, READER))] += 1
    print(f"   words of first lines dealt anew inside the hand, first words kept, {DEALS} deals: another paragraph opens with the target in {hits} deals = {100 * hits / DEALS:.2f} %")
    print(f"   the same with the first word as written (pdaiin, which opens two paragraphs and stands {sum(w == 'pdaiin' for ws in lines.values() for w in ws)} times in the book): {written} deals = {100 * written / DEALS:.2f} %")
    print(f"   number of repeated three-word openings in a deal -> deals: {dict(sorted(repeats.items()))}; the book has {len(repeated(first, READER))}")

    print()
    print("== 3. the two lines beyond the third word")
    base = lines["f66r.50"]
    other = lines["f86v5.7"]
    for at in range(max(len(base), len(other))):
        a = base[at] if at < len(base) else "-"
        b = other[at] if at < len(other) else "-"
        print(f"   place {at + 1}: {a:10s} {b:10s} likeness {likeness(a, b):.2f}")
    for name, span in (("words 4 to 9", range(3, 9)), ("words 1 to 3", range(0, 3))):
        scores = []
        for locus, words in first.items():
            if locus == "f66r.50" or len(words) < 9:
                continue
            scores.append((sum(likeness(base[at], words[at]) for at in span) / len(span), locus))
        scores.sort(reverse=True)
        rank = [locus for _, locus in scores].index("f86v5.7") + 1
        mine = [s for s, locus in scores if locus == "f86v5.7"][0]
        print(f"   {name}: likeness of f86v5.7 to f66r.50 {mine:.3f}; rank {rank} of {len(scores)} first lines of nine words or more; best five: " + ", ".join(f"{l} {s:.3f}" for s, l in scores[:5]))
    free = []
    for locus, words in first.items():
        if locus == "f66r.50" or len(words) < 9:
            continue
        free.append((sum(max(likeness(a, b) for b in words[3:]) for a in base[3:]) / len(base[3:]), locus))
    free.sort(reverse=True)
    rank = [locus for _, locus in free].index("f86v5.7") + 1
    print(f"   words 4 to 9 of f66r.50, each against its best partner anywhere after the third word: f86v5.7 rank {rank} of {len(free)}; best five: " + ", ".join(f"{l} {s:.3f}" for s, l in free[:5]))

    rng = random.Random(17)
    real_scores = sorted((sum(likeness(base[at], words[at]) for at in range(3, 9)) / 6 for locus, words in first.items() if locus != "f66r.50" and len(words) >= 9), reverse=True)
    hosts = [words for locus, words in first.items() if locus not in ("f66r.50", "f86v5.7") and len(words) >= 9]
    alphabet = sorted({g for words in first.values() for w in words for g in GLYPHS.findall(w)})
    for kept in (1, 2, 3):
        ranks = []
        for _ in range(PLANTS):
            fake = list(rng.choice(hosts)[:9])
            for at in rng.sample(range(3, 9), kept):
                glyphs = GLYPHS.findall(base[at])
                glyphs[rng.randrange(len(glyphs))] = rng.choice(alphabet)
                fake[at] = "".join(glyphs)
            score = sum(likeness(base[at], fake[at]) for at in range(3, 9)) / 6
            ranks.append(1 + sum(other > score for other in real_scores))
        ranks.sort()
        print(f"   planted: a first line that keeps {kept} of the six words 4 to 9 of f66r.50 with one sign changed, {PLANTS} plants: median rank {ranks[len(ranks) // 2]} of {len(real_scores) + 1}, among the first five in {100 * sum(r <= 5 for r in ranks) / PLANTS:.0f} %, among the first fifty in {100 * sum(r <= 50 for r in ranks) / PLANTS:.0f} %")

    print()
    print("== 4. control for the search: the ring's words in shuffled order, and other runs of three ring words")
    opening_forms = defaultdict(list)
    for locus, words in first.items():
        if locus.startswith("f66r."):
            continue
        for chosen, name in ((READER, "reader"), (frozenset(RULES), "all")):
            opening_forms[name, tuple(form(w, chosen, at == 0) for at, w in enumerate(words[:3]))].append(locus)
    real = RING3[:3]
    for chosen, name in ((READER, "reader"), (frozenset(RULES), "all")):
        key = tuple(form(w, chosen, at == 0) for at, w in enumerate(real))
        print(f"   the real first three words, merging '{name}': paragraphs outside f66r that open so: {opening_forms.get((name, key), [])}")
    rng = random.Random(3)
    for label, pool in (("ring 3 (18 words)", RING3), ("rings 3 and 1 (48 words)", RING3 + RING1)):
        got = Counter()
        for _ in range(SHUFFLES):
            words = rng.sample(pool, 3)
            for chosen, name in ((READER, "reader"), (frozenset(RULES), "all")):
                key = tuple(form(w, chosen, at == 0) for at, w in enumerate(words))
                got[name] += bool(opening_forms.get((name, key)))
        print(f"   first three words of {label} in shuffled order, {SHUFFLES} shuffles: a paragraph outside f66r opens so in {got['reader']} (reader's merging) and {got['all']} (all rules)")
    trigrams = defaultdict(list)
    for locus, words in lines.items():
        if locus.startswith("f57v."):
            continue
        forms = [form(w, READER, False) for w in words]
        for at in range(len(forms) - 2):
            trigrams[tuple(forms[at:at + 3])].append((locus, at))
    print("   every run of three neighbouring words of the rings (marks stepped over): places in the book with the same three forms side by side")
    for label, ring in (("ring 3", RING3), ("ring 1", RING1)):
        found = 0
        for at in range(len(ring) - 2):
            key = tuple(form(w, READER, False) for w in ring[at:at + 3])
            places = trigrams.get(key, [])
            if places:
                found += 1
                print(f"      {label} {' '.join(ring[at:at + 3])}: " + "; ".join(f"{l} word {a + 1} ({' '.join(lines[l][a:a + 3])}){' opens a paragraph' if meta[l]['opens'] and a == 0 else ''}" for l, a in places))
        print(f"      {label}: {found} of {len(ring) - 2} runs stand somewhere in the book")
    pairs = defaultdict(list)
    for locus, words in lines.items():
        if locus.startswith("f57v."):
            continue
        forms = [form(w, READER, False) for w in words]
        for at in range(len(forms) - 1):
            pairs[tuple(forms[at:at + 2])].append(locus)
    for label, ring in (("ring 3", RING3), ("ring 1", RING1)):
        counts = [(" ".join(ring[at:at + 2]), len(pairs.get(tuple(form(w, READER, False) for w in ring[at:at + 2]), []))) for at in range(len(ring) - 1)]
        print(f"      {label}, runs of two words and their places in the book: " + ", ".join(f"{pair} {n}" for pair, n in counts if n))


def repeated(first: dict[str, list[str]], chosen: frozenset, meta: dict | None = None) -> dict[tuple, list[str]]:
    seen = defaultdict(list)
    for locus, words in first.items():
        opens = True if meta is None else meta[locus]["opens"]
        seen[tuple(form(word, chosen, at == 0 and opens) for at, word in enumerate(words[:3]))].append(locus)
    return {gram: loci for gram, loci in seen.items() if len(loci) > 1}


def show(again: dict[tuple, list[str]], first: dict[str, list[str]]) -> str:
    return f"{len(again)}: " + "; ".join(f"{' '.join(gram)} at {', '.join(loci)}" for gram, loci in again.items())


def deal(first: dict[str, list[str]], by_hand: dict[str, list[str]], rng: random.Random) -> dict[str, list[str]]:
    dealt = {}
    for loci in by_hand.values():
        pool = [word for locus in loci for word in first[locus][1:]]
        rng.shuffle(pool)
        used = 0
        for locus in loci:
            size = len(first[locus]) - 1
            dealt[locus] = [first[locus][0]] + pool[used:used + size]
            used += size
    return dealt


def likeness(a: str, b: str) -> float:
    x = GLYPHS.findall(a)
    y = GLYPHS.findall(b)
    row = list(range(len(y) + 1))
    for i, gx in enumerate(x, 1):
        new = [i]
        for j, gy in enumerate(y, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (gx != gy)))
        row = new
    return 1 - row[-1] / max(len(x), len(y), 1)


def form(word: str, chosen: frozenset, first_of_paragraph: bool) -> str:
    if "G2" in chosen and first_of_paragraph:
        word = re.sub(r"^[ptkf]", "", word)
    if "G" in chosen and first_of_paragraph:
        word = re.sub(r"^[ptkf](?=d)", "", word)
    if "Q" in chosen:
        word = re.sub(r"^qo", "o", word)
    if "N" in chosen:
        word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    if "E" in chosen:
        word = re.sub(r"e+", "e", word)
    if "EDY" in chosen:
        word = re.sub(r"edy$", "ey", word)
    if "KT" in chosen:
        word = word.replace("cth", "ckh").replace("t", "k")
    if "PF" in chosen:
        word = word.replace("cfh", "cph").replace("f", "p")
    if "SH" in chosen:
        word = word.replace("sh", "ch")
    if "I" in chosen:
        word = re.sub(r"i+", "i", word)
    if "DY" in chosen:
        word = re.sub(r"dy$", "y", word)
    return word


def read() -> tuple[dict[str, list[str]], dict[str, dict]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    meta = {}
    for row in rows:
        locus = f"{row['page']}.{row['locus']}"
        lines[locus].append(row["written"])
        meta[locus] = {"kind": row["kind"], "opens": row["opens"] == "1", "hand": row["hand"], "language": row["language"]}
    return dict(lines), meta


if __name__ == "__main__":
    sys.exit(main())
