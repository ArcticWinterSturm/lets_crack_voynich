"""
Hunt for numbers in the Voynich manuscript, four ways. (RemoteFox, 2 Oct 2026)

1. rare: every rare sign of the transcription (@NNN; codes, rare EVA letters): how often, on which pages,
   in which kind of locus, alone / first / last / inside a word, and where several of them meet.
   Written to numerals_hunt.tsv.
2. columns: loci that hold single signs (margin columns of f49v, f66r, f76r, the rings of f57v) and runs of
   single-sign words inside the text; period of the sequences, count against the lines next to them.
3. words: how number words 1-12 behave in real texts (share, decay from "one" up, clumping, length), a blind
   search for a small group of words with that fingerprint, its power on real texts with every word replaced
   by a code and on number words planted into the Voynich recipes, and the search on the Voynich sections.
4. strokes: i / ii / iii and e / ee / eee by section and hand, and where daiin / dain / daiiin stand.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/numerals_hunt.py [rare|columns|words|strokes]
"""

from __future__ import annotations

import re
import sys
import math
import numpy
import random
import itertools
import statistics
from pathlib import Path
from q_marker import LOCUS
from dataclasses import field
from q_marker import PAGE_VAR
from lm_gain import read_text
from collections import Counter
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from collections import defaultdict

RARE_LETTERS = "xvzjbugI"
SIGN = re.compile(r"@\d+;|\{[^}]*\}|c[ktpf]h|ch|sh|.")
SECTIONS = {"H": "herbář", "S": "recepty", "B": "lázně", "Z": "zodiak", "A": "astronomie", "C": "kosmologie", "P": "farmacie", "T": "text"}
KINDS = {"P": "odstavec", "L": "popisek", "C": "kruh", "R": "paprsek"}
OUTPUT = Path("numerals_hunt.tsv")

NUMBER_WORDS = {
    "latin": [
        "unus una unum unius uni uno unam unum",
        "duo duae due duas duos duorum duarum duobus duabus",
        "tres tria trium tribus",
        "quattuor quatuor",
        "quinque",
        "sex",
        "septem",
        "octo",
        "novem",
        "decem",
        "undecim",
        "duodecim",
    ],
    "italian": ["uno una un", "due dui doi duo duoi", "tre", "quattro quatro", "cinque", "sei", "sette", "otto", "nove", "dieci diece", "undici", "dodici"],
    "german": [
        "ein eins eine einen einem einer eines ain",
        "zwei zwey zwen zwo zwai zwene zwu",
        "drei drey dri driu dreu",
        "vier fier",
        "funf fumf funff vunf",
        "sechs sehs sex",
        "sieben siben",
        "acht aht",
        "neun niun newn nun",
        "zehen zehn zen",
        "elf eilf einlif",
        "zwelf zwolf zwelif",
    ],
    "castilian": ["uno una un vn vna vno", "dos", "tres", "cuatro quatro", "cinco", "seis seys", "siete", "ocho", "nueve", "diez", "once onze", "doce doze"],
    "french": ["un une ung", "deux deus", "trois troys", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze"],
    "czech": [
        "jeden jedna jedno jednu jednoho",
        "dva dve dvu dvou",
        "tri trzi",
        "ctyri ctyrzi",
        "pet",
        "sest",
        "sedm",
        "osm",
        "devet",
        "deset",
        "jedenact",
        "dvanact",
    ],
}
ROMAN = ["i j", "ii ij", "iii iij", "iiii iv iiij", "v", "vi vj", "vii vij", "viii viij", "ix viiii", "x", "xi xj", "xii xij"]
LANGUAGE_OF = {
    "latin": "latin",
    "italian": "italian",
    "italianmed": "italian",
    "mhg": "german",
    "enhg": "german",
    "castilian": "castilian",
    "frm": "french",
    "oldczech": "czech",
}
MIN_WORDS = 8000
MIN_SHARE = 0.002
CHUNK = 60
TOP = 150
GROUP = 8
SHUFFLES = 10
VOYNICH_PARTS = {
    "recepty (B, ruka 3)": lambda p: p.section == "S",
    "lázně (B, ruka 2)": lambda p: p.section == "B",
    "herbář A (ruka 1)": lambda p: p.section == "H" and p.language == "A",
    "herbář B": lambda p: p.section == "H" and p.language == "B",
    "farmacie": lambda p: p.section == "P",
}


def main() -> None:
    wanted = sys.argv[1:] or ["rare", "columns", "words", "strokes"]
    pages = read_raw()
    if "rare" in wanted:
        rare(pages)
    if "columns" in wanted:
        columns(pages)
    if "words" in wanted:
        words(pages)
    if "strokes" in wanted:
        strokes(pages)


def rare(pages: list[Page]) -> None:
    found = defaultdict(list)
    for page in pages:
        for locus in page.loci:
            for word in locus.words:
                for place, sign in enumerate(word):
                    for name in rare_signs(sign):
                        found[name].append((page, locus, word, where_in_word(word, place, sign), word is locus.words[-1] and locus.kind[0] == "P"))

    rows = ["sign\tcount\tpages\tkinds\talone\tfirst\tinside\tlast\tin ligature\tin the last word of a text line\tsections\tplaces"]
    print(f"  {'sign':<8}{'count':>6}{'pages':>6}  {'alone/first/inside/last/ligature':<34}{'line end':>9}  {'kinds':<34}pages")
    for name, uses in sorted(found.items(), key=lambda item: -len(item[1])):
        position = Counter(use[3] for use in uses)
        kinds = Counter(KINDS.get(use[1].kind[0], use[1].kind) for use in uses)
        sections = Counter(SECTIONS.get(use[0].section, use[0].section) for use in uses)
        where = Counter(use[0].name for use in uses)
        shown = "/".join(str(position[p]) for p in ("alone", "first", "inside", "last", "ligature"))
        text = lambda counter: ", ".join(f"{k} {n}" for k, n in counter.most_common())
        line_end = sum(use[4] for use in uses)
        print(f"  {name:<8}{len(uses):>6}{len(where):>6}  {shown:<34}{line_end:>9}  {text(kinds):<34}{text(where)[:90]}")
        places = "; ".join(f"{use[1].name} {show(use[2])}" for use in uses[:40])
        rows.append("\t".join([name, str(len(uses)), str(len(where)), text(kinds), *(str(position[p]) for p in ("alone", "first", "inside", "last", "ligature")), str(line_end), text(sections), places]))
    OUTPUT.write_text("\n".join(rows) + "\n")

    total = sum(len(uses) for uses in found.values())
    alone = sum(use[3] == "alone" for uses in found.values() for use in uses)
    codes = [name for name in found if name.startswith("@")]
    print(f"\n  {len(found)} rare signs, {total} uses, {alone} of them standing alone; {len(codes)} @codes, {sum(len(found[c]) == 1 for c in codes)} of them seen once")

    print("\n  loci with three or more rare signs:")
    for page in pages:
        for locus in page.loci:
            names = [name for word in locus.words for sign in word for name in rare_signs(sign)]
            if len(names) >= 3:
                print(f"     {locus.name:<12}{locus.kind:<4}{len(names):>3}  {' '.join(names)[:150]}")

    print("\n  pages by number of rare signs (top 15), with the share expected from the size of the page:")
    per_page = Counter(use[0].name for uses in found.values() for use in uses)
    size = {page.name: sum(len(w) for locus in page.loci for w in locus.words) for page in pages}
    everything = sum(size.values())
    for name, count in per_page.most_common(15):
        print(f"     {name:<8}{count:>4}   expected {total * size[name] / everything:5.1f}")

    print("\n  rare signs by section, per 1000 signs:")
    by_section = Counter(use[0].section for uses in found.values() for use in uses)
    section_size = Counter()
    for page in pages:
        section_size[page.section] += size[page.name]
    for section, count in by_section.most_common():
        print(f"     {SECTIONS.get(section, section):<12}{count:>5}{1000 * count / section_size[section]:>7.2f}")


def rare_signs(sign: str) -> list[str]:
    if sign.startswith("{"):
        return re.findall(r"@\d+;", sign) + [c for c in re.sub(r"@\d+;", "", sign) if c in RARE_LETTERS]

    return [sign] if sign.startswith("@") or sign in RARE_LETTERS else []


def where_in_word(word: list[str], place: int, sign: str) -> str:
    if sign.startswith("{"):
        return "ligature"
    if len(word) == 1:
        return "alone"
    if place == 0:
        return "first"

    return "last" if place == len(word) - 1 else "inside"


def show(word: list[str]) -> str:
    return "".join(word)


def columns(pages: list[Page]) -> None:
    by_name = {page.name: page for page in pages}
    print("\n  loci made of one sign, by page:")
    for page in pages:
        single = [locus for locus in page.loci if locus.kind[0] == "L" and len(locus.words) == 1 and len(locus.words[0]) == 1]
        if single:
            print(f"     {page.name:<8}{len(single):>3}  {' '.join(show(l.words[0]) for l in single)}")

    for name in ("f49v", "f76r"):
        page = by_name[name]
        print(f"\n  {name}: margin sign and the number of text lines up to the next margin sign")
        current = None
        rows = []
        for locus in page.loci:
            if locus.kind[0] == "L":
                current = [show(locus.words[0]), 0, False]
                rows.append(current)
            elif current:
                current[1] += 1
                current[2] = current[2] or locus.paragraph_end
        print("     " + "  ".join(f"{sign}:{lines}{'¶' if end else ''}" for sign, lines, end in rows))
        print(f"     text lines {sum(l.kind[0] == 'P' for l in page.loci)}, margin signs {len(rows)}, paragraphs {sum(l.paragraph_start for l in page.loci)}")

    ring = [show(w) for w in by_name["f57v"].loci[2].words]
    print(f"\n  f57v ring of single signs: {len(ring)} signs")
    for period in range(2, 30):
        same = sum(ring[i] == ring[i + period] for i in range(len(ring) - period))
        if same / (len(ring) - period) > 0.6:
            print(f"     period {period}: {same}/{len(ring) - period} positions repeat;  " + " ".join(ring[:period]))
    for start in range(0, len(ring), 17):
        print("       " + " ".join(f"{s:<6}" for s in ring[start : start + 17]))
    inner = [show(w) for w in by_name["f57v"].loci[4].words]
    print(f"     fourth ring: {' '.join(inner)}")
    known = set(ring[:17])
    print(f"     signs of the fourth ring that are in the 17-sign row: {sum(s in known for s in inner if len(s) <= 6 and len(SIGN.findall(s)) == 1)} of {sum(len(SIGN.findall(s)) == 1 for s in inner)} single signs")

    column = [show(l.words[0]) for l in by_name["f66r"].loci if l.kind == "L0" and 16 <= int(l.name.split(".")[1]) <= 49]
    print(f"\n  f66r column: {len(column)} items, {len(set(column))} different: {' '.join(column)}")
    print(f"     counts: {Counter(column).most_common()}")
    print(f"     in the f57v row: {sum(s in known for s in column)} of {len(column)}; text lines on the page {sum(l.kind[0] == 'P' for l in by_name['f66r'].loci)}, words in the left column {sum(l.kind == 'L0' and int(l.name.split('.')[1]) <= 15 for l in by_name['f66r'].loci)}")
    margin = [show(l.words[0]) for l in by_name["f49v"].loci if l.kind[0] == "L"]
    print(f"     f49v column in the f57v row: {sum(s in known for s in margin)} of {len(margin)}")
    repeated_runs(margin, "f49v", random.Random(5))
    repeated_runs(column, "f66r", random.Random(5))
    for name, sequence in (("f49v", margin), ("f66r", column)):
        best = max(range(2, 12), key=lambda p: sum(sequence[i] == sequence[i + p] for i in range(len(sequence) - p)) / (len(sequence) - p))
        print(f"     {name}: best period {best}, {sum(sequence[i] == sequence[i + best] for i in range(len(sequence) - best))}/{len(sequence) - best} positions repeat")

    print("\n  runs of three or more one-sign words inside one locus:")
    for page in pages:
        for locus in page.loci:
            run = []
            for word in locus.words + [["", ""]]:
                if len(word) == 1:
                    run.append(word[0])
                    continue
                if len(run) >= 3:
                    print(f"     {locus.name:<12}{locus.kind:<4}{' '.join(run)[:160]}")
                run = []

    text = [locus for page in pages for locus in page.loci if locus.kind[0] == "P"]
    one = Counter(word[0] for locus in text for word in locus.words if len(word) == 1)
    total = sum(len(locus.words) for locus in text)
    print(f"\n  one-sign words in paragraph text: {sum(one.values())} of {total} words ({100 * sum(one.values()) / total:.1f} %): {one.most_common(14)}")

    print("\n  cycles of seven: sequences of 7 different words or signs that come back in the same order")
    for unit, sequences in (("words", [(l.name, [show(w) for w in l.words]) for p in pages for l in p.loci]), ("first words of lines, by page", [(p.name, [show(l.words[0]) for l in p.loci if l.kind[0] == "P" and l.words]) for p in pages]), ("labels, by page", [(p.name, [show(l.words[0]) for l in p.loci if l.kind[0] == "L" and l.words]) for p in pages])):
        hits = []
        for name, sequence in sequences:
            for period in range(2, 21):
                for start in range(len(sequence) - 2 * period + 1):
                    block = sequence[start : start + period]
                    if len(set(block)) >= period - period // 8 and block == sequence[start + period : start + 2 * period]:
                        hits.append((period, name, " ".join(block)))
        periods = Counter(period for period, _, _ in hits)
        print(f"     {unit}: repeats by period {dict(sorted(periods.items()))}")
        for period, name, block in {(period, name): (period, name, block) for period, name, block in reversed(hits)}.values():
            if period >= 3:
                print(f"        period {period} at {name}: {block[:100]}")


def repeated_runs(sequence: list[str], name: str, rng: random.Random) -> None:
    longest = lambda signs: max((n for n in range(1, len(signs)) for a in range(len(signs) - n + 1) for b in range(a + 1, len(signs) - n + 1) if signs[a : a + n] == signs[b : b + n]), default=0)
    own = longest(sequence)
    runs = {" ".join(sequence[a : a + own]) for a in range(len(sequence) - own + 1) for b in range(a + 1, len(sequence) - own + 1) if sequence[a : a + own] == sequence[b : b + own]}
    mixed = [longest(rng.sample(sequence, len(sequence))) for _ in range(2000)]
    print(f"     {name}: longest run of signs that comes twice: {own} ({'; '.join(runs)}); the same signs mixed: mean {statistics.mean(mixed):.1f}, as long or longer in {sum(m >= own for m in mixed)} of {len(mixed)}")


def words(pages: list[Page]) -> None:
    rng = random.Random(7)
    texts = {}
    for path in sorted(Path("period").glob("*.txt")):
        language = LANGUAGE_OF.get(path.stem.split("_")[0])
        if language is None:
            continue

        tokens = read_text(path.stem)
        if len(tokens) >= MIN_WORDS:
            texts[path.stem] = (tokens, number_values(language))

    print(f"\n  number words in {len(texts)} real texts (2-12 = words for two to twelve and Roman numerals ii-xii)")
    print(f"  {'text':<46}{'words':>8}{'one %':>7}{'2-12 %':>8}{'roman %':>8}{'2>3>4':>7}{'clump':>7}{'near':>7}{'(mixed)':>8}{'length':>8}")
    rich = []
    summary = []
    for name, (tokens, values) in texts.items():
        row = fingerprint(tokens, values, rng)
        summary.append(row)
        if row.share >= MIN_SHARE:
            rich.append(name)
            print(f"  {name[:45]:<46}{len(tokens):>8}{100 * row.one:>7.2f}{100 * row.share:>8.2f}{100 * row.roman:>8.2f}{row.decay:>7}{row.clump:>7.2f}{row.near:>7.2f}{row.near_shuffled:>8.2f}{row.length:>8.2f}")
    middle = lambda values: statistics.median(values)
    print(f"  all {len(summary)} texts, median: 2-12 {100 * middle([r.share for r in summary]):.2f} %; with 2-12 over {100 * MIN_SHARE:.1f} %: {len(rich)} texts, clump {middle([r.clump for r in summary if r.share >= MIN_SHARE]):.2f}, another number word within 10 words {middle([r.near for r in summary if r.share >= MIN_SHARE]):.2f} (same words mixed {middle([r.near_shuffled for r in summary if r.share >= MIN_SHARE]):.2f}), length against the average word {middle([r.length for r in summary if r.share >= MIN_SHARE]):.2f}")
    counts = Counter()
    for name in rich:
        tokens, values = texts[name]
        counts.update(values[t] for t in tokens if t in values)
    print("  counts by value over these texts: " + "  ".join(f"{v}:{counts[v]}" for v in range(1, 13)))
    strokes_written = Counter(t for name in rich for t in texts[name][0] if t in ("ii", "iii", "iiii", "ij", "iij", "iiij"))
    print(f"  Roman numerals written with strokes: ii {strokes_written['ii'] + strokes_written['ij']}, iii {strokes_written['iii'] + strokes_written['iij']}, iiii {strokes_written['iiii'] + strokes_written['iiij']}")

    print(f"\n  blind search on the same texts, every word replaced by a code: the best group of {GROUP} words that clump together")
    print(f"  {'text':<46}{'number words in top ' + str(TOP):>26}{'in best group':>15}{'in best 3 groups':>18}{'own z':>8}")
    hits = []
    for name in rich:
        tokens, values = texts[name]
        codes = {}
        masked = [codes.setdefault(t, f"w{len(codes)}") for t in tokens]
        truth = {codes[t] for t in codes if values.get(t, 0) >= 2}
        groups, names, correlation = clumping_groups(masked)
        present = [n for n in names if n in truth]
        if len(present) < 3:
            continue

        best = sum(w in truth for w in groups[0][1])
        three = max(sum(w in truth for w in g) for _, g in groups[:3])
        z = own_score(present, names, correlation, rng)
        hits.append((best, three, len(present), z))
        print(f"  {name[:45]:<46}{len(present):>26}{best:>15}{three:>18}{z:>8.1f}")
    print(f"  texts where at least half of the best group are number words: {sum(b >= GROUP // 2 for b, _, _, _ in hits)} of {len(hits)}; in one of the best three groups: {sum(t >= GROUP // 2 for _, t, _, _ in hits)}; number words clump more than random words of the same rank (z > 3): {sum(z > 3 for _, _, _, z in hits)}")

    sections = voynich_sections(pages)
    print(f"\n  the same search on the Voynich text (chunks of {CHUNK} words in page order)")
    for name, tokens in sections.items():
        groups, names, correlation = clumping_groups(tokens)
        null = []
        for _ in range(SHUFFLES):
            shuffled = rng.sample(tokens, len(tokens))
            null.append(clumping_groups(shuffled)[0][0][0])
        print(f"\n     {name}: {len(tokens)} words; best group score {groups[0][0]:.3f}; shuffled words {statistics.mean(null):.3f} ± {statistics.stdev(null):.3f}")
        counts = Counter(tokens)
        for score, group in groups[:3]:
            print(f"        {score:.3f}  " + " ".join(f"{w}({counts[w]})" for w in group))
        pages_null = page_shuffled_score(pages, name, rng)
        if pages_null:
            print(f"        words shuffled inside each page: best group {pages_null[0]:.3f} ± {pages_null[1]:.3f}")

    print("\n  planted number words: positions of the number words of a real text copied into the Voynich recipes")
    recipes = sections["recepty (B, ruka 3)"]
    for name in rich:
        tokens, values = texts[name]
        if len(tokens) < len(recipes):
            continue

        planted = list(recipes)
        truth = set()
        for place, token in enumerate(tokens[: len(recipes)]):
            if values.get(token, 0) >= 2:
                planted[place] = f"N{values[token]}"
                truth.add(planted[place])
        groups, names, correlation = clumping_groups(planted)
        present = [n for n in names if n in truth]
        if len(present) < 3:
            continue

        best = sum(w in truth for w in groups[0][1])
        print(f"     {name[:45]:<46} planted {sum(t in truth for t in planted):>4} tokens, {len(present)} types in top {TOP}; in best group {best}, in best three {max(sum(w in truth for w in g) for _, g in groups[:3])}; own z {own_score(present, names, correlation, rng):.1f}")


def strokes(pages: list[Page]) -> None:
    rng = random.Random(3)
    text = [(page, locus) for page in pages for locus in page.loci if locus.kind[0] == "P"]
    groups = defaultdict(Counter)
    for page, locus in text:
        key = f"{SECTIONS.get(page.section, page.section)}, ruka {page.hand}"
        for word in locus.words:
            name = show(word)
            groups[key]["words"] += 1
            ending = re.search(r"a(i+)n$", name)
            if ending:
                groups[key][f"i{min(len(ending.group(1)), 4)}"] += 1
            run = max((len(r) for r in re.findall(r"e+", name)), default=0)
            if run:
                groups[key][f"e{min(run, 4)}"] += 1
            for form in ("dain", "daiin", "daiiin"):
                groups[key][form] += name == form

    print("\n  strokes by section and hand (paragraph text): words ending -ain / -aiin / -aiiin, and the longest run of e in a word")
    print(f"  {'':<24}{'words':>7}{'-a(i)n %':>10}{'i : ii : iii (%)':>20}{'e-words %':>11}{'e : ee : eee (%)':>20}{'dain/daiin/daiiin per 1000':>30}")
    for key, c in sorted(groups.items(), key=lambda item: -item[1]["words"]):
        if c["words"] < 1000:
            continue

        i_total = c["i1"] + c["i2"] + c["i3"] + c["i4"]
        e_total = c["e1"] + c["e2"] + c["e3"] + c["e4"]
        i_shares = " : ".join(f"{100 * c[k] / i_total:.0f}" for k in ("i1", "i2", "i3"))
        e_shares = " : ".join(f"{100 * c[k] / e_total:.0f}" for k in ("e1", "e2", "e3"))
        d_rates = " / ".join(f"{1000 * c[k] / c['words']:.1f}" for k in ("dain", "daiin", "daiiin"))
        print(f"  {key:<24}{c['words']:>7}{100 * i_total / c['words']:>10.1f}{i_shares:>20}{100 * e_total / c['words']:>11.1f}{e_shares:>20}{d_rates:>30}   ({c['dain']} / {c['daiin']} / {c['daiiin']})")

    for label, test in (("recepty", VOYNICH_PARTS["recepty (B, ruka 3)"]), ("herbář A", VOYNICH_PARTS["herbář A (ruka 1)"]), ("lázně", VOYNICH_PARTS["lázně (B, ruka 2)"])):
        paragraphs = []
        for page, locus in text:
            if not test(page):
                continue
            if locus.paragraph_start or not paragraphs:
                paragraphs.append([])
            if locus.words:
                paragraphs[-1].append([show(w) for w in locus.words])
        paragraphs = [p for p in paragraphs if sum(len(line) for line in p) >= 8]
        everything = [w for p in paragraphs for line in p for w in line]
        print(f"\n  {label}: {len(paragraphs)} paragraphs, {len(everything)} words. Where the -aiin words stand (share of the words at that place; in brackets the share over the whole section)")
        for family, member in (("daiin", lambda w: w == "daiin"), ("dain", lambda w: w == "dain"), ("any -ain/-aiin/-aiiin", ends_in_strokes), ("aiin, ain alone", lambda w: w in ("aiin", "ain"))):
            base = sum(member(w) for w in everything) / len(everything)
            places = {
                "first of paragraph": [p[0][0] for p in paragraphs],
                "last of paragraph": [p[-1][-1] for p in paragraphs],
                "in last line": [w for p in paragraphs for w in p[-1]],
                "first of line": [line[0] for p in paragraphs for line in p[1:]],
                "last of line": [line[-1] for p in paragraphs for line in p[:-1]],
                "second": [line[1] for p in paragraphs for line in p if len(line) > 2],
                "last but one": [line[-2] for p in paragraphs for line in p if len(line) > 2],
            }
            shown = []
            for place, found in places.items():
                share = sum(member(w) for w in found) / len(found)
                deviation = (share - base) / math.sqrt(base * (1 - base) / len(found))
                shown.append(f"{place} {100 * share:.1f} % ({deviation:+.1f} sd)")
            print(f"     {family:<22}[{100 * base:.2f} %]  " + "; ".join(shown))

        empty = sum(not any(ends_in_strokes(w) for line in p for w in line) for p in paragraphs)
        sizes = [sum(len(line) for line in p) for p in paragraphs]
        mixed = []
        for _ in range(200):
            shuffled = rng.sample(everything, len(everything))
            start = 0
            count = 0
            for size in sizes:
                count += not any(ends_in_strokes(w) for w in shuffled[start : start + size])
                start += size
            mixed.append(count)
        print(f"     paragraphs with no -aiin word at all: {empty} of {len(paragraphs)}; words mixed over the section: {statistics.mean(mixed):.1f} ± {statistics.stdev(mixed):.1f}")

        before = Counter()
        after = Counter()
        for paragraph in paragraphs:
            for line in paragraph:
                for a, b in itertools.pairwise(line):
                    if b in ("daiin", "dain", "aiin", "ain"):
                        before[a] += 1
                    if a in ("daiin", "dain", "aiin", "ain"):
                        after[b] += 1
        rate = Counter(everything)
        total = sum(before.values())
        top = ", ".join(f"{w} {n} (by chance {total * rate[w] / len(everything):.1f})" for w, n in before.most_common(5))
        top_after = ", ".join(f"{w} {n} (by chance {sum(after.values()) * rate[w] / len(everything):.1f})" for w, n in after.most_common(5))
        print(f"     the word before daiin / dain / aiin / ain ({total} pairs, {len(before)} different): {top}")
        print(f"     the word after: {top_after}")

    lines = [(page.name, [show(w) for w in locus.words]) for page, locus in text]
    own = sum(two_counts_of_one_stem(line) for _, line in lines)
    with_strokes = sum(any(ends_in_strokes(w) for w in line) for _, line in lines)
    by_page = defaultdict(list)
    for name, line in lines:
        by_page[name] += line
    mixed = []
    for _ in range(20):
        pool = [w for found in by_page.values() for w in rng.sample(found, len(found))]
        start = 0
        count = 0
        for _, line in lines:
            count += two_counts_of_one_stem(pool[start : start + len(line)])
            start += len(line)
        mixed.append(count)
    print(f"\n  the same stem with two different stroke counts in one line (dain ... daiin): {own} lines of {with_strokes}; words mixed inside each page: {statistics.mean(mixed):.0f} ± {statistics.stdev(mixed):.0f}")


def ends_in_strokes(word: str) -> bool:
    return re.search(r"ai+n$", word) is not None


def two_counts_of_one_stem(line: list[str]) -> bool:
    stems = defaultdict(set)
    for word in line:
        ending = re.search(r"^(.*a)(i+)n$", word)
        if ending:
            stems[ending.group(1)].add(len(ending.group(2)))
    return any(len(counts) > 1 for counts in stems.values())


def number_values(language: str) -> dict[str, int]:
    values = {}
    for value, forms in enumerate(ROMAN, 1):
        for form in forms.split():
            if len(form) > 1:
                values[form] = value
    for value, forms in enumerate(NUMBER_WORDS[language], 1):
        for form in forms.split():
            values[form] = value

    return values


def fingerprint(tokens: list[str], values: dict[str, int], rng: random.Random) -> Fingerprint:
    roman = {form for forms in ROMAN for form in forms.split()}
    marks = [values.get(t, 0) >= 2 for t in tokens]
    counts = Counter(values[t] for t in tokens if t in values)
    total = sum(marks)
    if total < 5:
        return Fingerprint(counts[1] / len(tokens), total / len(tokens), 0, "", 0, 0, 0, 0)

    shuffled = rng.sample(marks, len(marks))
    decay = "".join(">" if counts[v] > counts[v + 1] else "<" for v in (2, 3, 4))
    length = statistics.mean(len(t) for t, m in zip(tokens, marks) if m) / statistics.mean(len(t) for t in tokens)
    return Fingerprint(
        one=counts[1] / len(tokens),
        share=total / len(tokens),
        roman=sum(t in roman and t in values and values[t] >= 2 for t in tokens) / len(tokens),
        decay=decay,
        clump=dispersion(marks) / dispersion(shuffled),
        near=neighbours(marks),
        near_shuffled=neighbours(shuffled),
        length=length,
    )


def dispersion(marks: list[bool]) -> float:
    counts = [sum(marks[i : i + CHUNK]) for i in range(0, len(marks) - CHUNK + 1, CHUNK)]
    return statistics.variance(counts) / max(statistics.mean(counts), 1e-9)


def neighbours(marks: list[bool], reach: int = 10) -> float:
    places = [i for i, m in enumerate(marks) if m]
    close = sum(1 for a, b in itertools.pairwise(places) if b - a <= reach)
    return close / max(len(places), 1)


def clumping_groups(tokens: list[str]) -> tuple[list[tuple[float, list[str]]], list[str], list[list[float]]]:
    """
    Find groups of frequent words whose counts per chunk rise and fall together.

    Args:
        tokens: The text as a list of words (or codes).

    Returns:
        Groups (score, words) from the best down, each grown from a different seed and sharing at most half
        of its words with a better group; the frequent words; their correlation matrix.
    """
    names = [w for w, _ in Counter(tokens).most_common(TOP)]
    index = {w: i for i, w in enumerate(names)}
    chunks = len(tokens) // CHUNK
    matrix = numpy.zeros((len(names), chunks))
    for place, token in enumerate(tokens[: chunks * CHUNK]):
        if token in index:
            matrix[index[token], place // CHUNK] += 1
    correlation = numpy.corrcoef(matrix)
    numpy.fill_diagonal(correlation, 0)

    found = []
    for seed in range(len(names)):
        group = [seed]
        while len(group) < GROUP:
            gain = correlation[group].mean(axis=0)
            gain[group] = -9
            group.append(int(gain.argmax()))
        score = correlation[numpy.ix_(group, group)].sum() / (GROUP * (GROUP - 1))
        found.append((float(score), sorted(group)))

    groups = []
    for score, group in sorted(found, reverse=True):
        if all(len(set(group) & set(other)) <= GROUP // 2 for _, other in groups):
            groups.append((score, group))
    return [(score, [names[i] for i in group]) for score, group in groups[:10]], names, correlation


def own_score(present: list[str], names: list[str], correlation, rng: random.Random) -> float:
    """How much more the given words clump with each other than random frequent words do, in standard deviations."""
    index = {w: i for i, w in enumerate(names)}
    mean = lambda group: sum(correlation[a][b] for a in group for b in group if a != b) / (len(group) * (len(group) - 1))
    own = mean([index[w] for w in present])
    null = [mean(rng.sample(range(len(names)), len(present))) for _ in range(300)]
    return (own - statistics.mean(null)) / statistics.stdev(null)


def voynich_sections(pages: list[Page]) -> dict[str, list[str]]:
    sections = {name: [show(w) for p in pages if test(p) for l in p.loci if l.kind[0] == "P" for w in l.words] for name, test in VOYNICH_PARTS.items()}
    sections["kruhy a paprsky"] = [show(w) for p in pages for l in p.loci if l.kind[0] in "CR" for w in l.words]
    return sections


def page_shuffled_score(pages: list[Page], name: str, rng: random.Random) -> tuple[float, float] | None:
    if name not in VOYNICH_PARTS or name in ("herbář B", "farmacie"):
        return None

    scores = []
    for _ in range(SHUFFLES):
        tokens = []
        for page in pages:
            if VOYNICH_PARTS[name](page):
                own = [show(w) for l in page.loci if l.kind[0] == "P" for w in l.words]
                tokens += rng.sample(own, len(own))
        scores.append(clumping_groups(tokens)[0][0][0])
    return statistics.mean(scores), statistics.stdev(scores)


def read_raw() -> list[Page]:
    """
    Read the transcription keeping rare signs, ligatures and one-sign loci.

    Returns:
        Pages in manuscript order; every word is a list of signs, where a sign is an EVA letter, a bench
        (ch, sh, ckh, ...), a rare sign code "@NNN;" or a ligature in braces.
    """
    pages = []
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VAR.findall(header.group(2)))
            pages.append(Page(header.group(1), variables.get("I", "?"), variables.get("H", "?"), variables.get("L", "?")))
            continue

        locus = LOCUS.match(raw)
        if not locus or not pages:
            continue

        text = locus.group(6)
        clean = re.sub(r"<![^>]*>", "", text).replace("<->", ".").replace("<~>", ".")
        clean = re.sub(r"<[^>]*>", "", clean)
        clean = re.sub(r"\[([^:\]]*)(?::[^\]]*)*\]", r"\1", clean).replace("'", "")
        found = [SIGN.findall(w) for w in re.split(r"[.,]", clean) if w and "?" not in w]
        pages[-1].loci.append(Locus(f"{locus.group(1)}.{locus.group(2)}", locus.group(4) + locus.group(5), found, "<%>" in text or locus.group(3) == "@", "<$>" in text))

    return pages


@dataclass
class Fingerprint:
    one: float
    share: float
    roman: float
    decay: str
    clump: float
    near: float
    near_shuffled: float
    length: float


@dataclass
class Locus:
    name: str
    kind: str
    words: list[list[str]]
    paragraph_start: bool
    paragraph_end: bool


@dataclass
class Page:
    name: str
    section: str
    hand: str
    language: str
    loci: list[Locus] = field(default_factory=list)


if __name__ == "__main__":
    main()
