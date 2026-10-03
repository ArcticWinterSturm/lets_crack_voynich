"""
Five questions about scripts, the head cipher and the fact sieve left open by the fourth review (2 Oct 2026).

- order(): a measure of word order that does not go blind in a script with free shapes. Three measures side by
  side: the held-out word-bigram gain of lm_gain.py over the class "first and last sign" ("gain"); the same
  gain after the signs of the text were merged into pairs by shape ("merged gain": two signs are one when
  swapping them in a word mostly gives another word of the text; learned from word counts only, so a text
  without order stays without order); and the information that the sign before the last of a word carries about
  the second sign of the next word, given both signs at the seam, above re-pairing inside every seam
  ("beyond seam", millibits). Checked on a list without order, on a planted partner (after a word comes its
  fixed partner with probability 0.5, 0.2 or 0.1), on real texts in the plain script and in scripts with free
  shapes 80:20 and 50:50, with the same words two places apart as the control for drift; then Voynich hands
  1, 2, 3 with their own shuffles and plants; seam() repeats the sign-level measure on the hands against 60
  shuffles of the words inside every line.
- fair(): the two script sieves recounted from their TSV files with the facts split into those that cannot
  hold for a transcribed text, those that follow from how the script or the shuffling is built, and the rest.
- neighbour(): a script in which the shape of a letter is picked by the letter next to it inside the word
  (2 or 3 shapes, the previous or the next letter, classes by the neighbouring sign or by frequency band of the letter, with
  letters sharing 8 or 5 signs and with positional shapes): bits per sign for every combination, and the
  whole sieve for the combinations with the fewest bits.
- blocks(): the head cipher "two+last" of keyword_cipher.py over a list shuffled in blocks of 300, 100 and 50
  words, for the texts of its main run and for its bursty texts.
- coverage(): where the head cipher loses the coverage by the ten most frequent words: the plaintext, the
  merging of words, the free ending, the prefix at the seam; and whether a cipher with a less free ending
  keeps the facts.

The word-bigram gain of the sieve is computed here by gain(), which returns the numbers of lm_gain.evaluate
(checked to 1e-15) about twenty times faster; facts.py itself is not changed.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_scripts.py [order | seam | fair | neighbour | blocks | coverage]
Tables go to todo_scripts.tsv, working files to SCRATCH.
"""

from __future__ import annotations

import sys
import csv
import json
import math
import facts
import numpy
import random
import statistics
import label_pages
import keyword_cipher
from facts import FACTS
from pathlib import Path
from facts import Context
from burst import adjacent
from head_ciphers import cut
from word_parts import split
from head_ciphers import rank
from head_ciphers import BETA
from head_ciphers import LINE
from lm_gain import read_text
from head_ciphers import SHEET
from head_ciphers import TASTE
from head_ciphers import WORDS
from sieve_scan import GENERAL
from gen_a import boundary_lift
from head_ciphers import OUTPUT
from collections import Counter
from bruteforce import prefixed
from head_ciphers import CHOICES
from head_ciphers import CLASSES
from multiprocessing import Pool
from lm_gain import voynich_class
from collections import defaultdict
from order_null import prefix_table
from lines import voynich_paragraphs
from variant_script_sieve import measure
from order_null import split as split_prefix
from variant_script_sieve import write as write_variants

SCRATCH = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-c0d3z-ai-voynich/701c0586-d6a2-40ae-a6c4-3b7f6def0885/scratchpad/todo_scripts")
GRID = [0, 0.005, 0.01, 0.02, 0.03] + [i / 20 for i in range(1, 20)]
SIZES = (23_000, 11_000)
FREE = {"plain": 0.0, "free 80:20": 0.2, "free 50:50": 0.5}
PLANTS = (0.5, 0.2)
IMPOSSIBLE = ("ending climate (mbit)",)
LISTED = ("word-bigram gain (bits)", "ending agreement (neighbours)", "coupling across line (mbit)")
SEAMED = ("word boundary coupling", "coupling inside line (mbit)")
RIGID = ("positional rigidity",)
BLIND = ("word-bigram gain (bits)",)
BLOCKS = (300, 100, 50)
ROUNDS = 6

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    facts.evaluate = lambda train, test, cls: gain(train, test, cls)
    chosen = sys.argv[1:] or ["order", "fair", "neighbour", "blocks", "coverage"]
    for name in chosen:
        {"order": order, "seam": seam, "fair": fair, "neighbour": neighbour, "blocks": blocks, "coverage": coverage}[name]()


def first_texts(size: int) -> list[str]:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > size:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    return sorted(groups.values())


def ends(word: Word) -> tuple[str, str]:
    return word[0], word[-1]


def gain(train: list[Line], test: list[Line], cls) -> tuple[float, float, float]:
    """
    lm_gain.evaluate (unigram, class bigram, word bigram in held-out bits per word), computed with arrays.
    """
    words = Counter(w for line in train for w in line)
    total = sum(words.values())
    in_class = defaultdict(Counter)
    for w, c in words.items():
        in_class[cls(w)][w] += c
    class_count = {k: sum(v.values()) for k, v in in_class.items()}
    transitions = defaultdict(Counter)
    successors = defaultdict(Counter)
    for line in train:
        for a, b in zip(line, line[1:]):
            transitions[cls(a)][cls(b)] += 1
            successors[a][b] += 1
    classes = Counter(cls(w) for line in train for w in line)
    after_class = {k: sum(v.values()) for k, v in transitions.items()}
    after_word = {k: sum(v.values()) for k, v in successors.items()}
    vocabulary = len(words) + 1

    rows = []
    for line in test:
        for previous, w in zip([None] + line[:-1], line):
            k = cls(w)
            members = in_class.get(k, {})
            inside = (members.get(w, 0) + 0.5) / (class_count.get(k, 0) + 0.5 * (len(members) + 1))
            base = (classes[k] + 0.5) / (total + 0.5 * (len(classes) + 1))
            row = transitions.get(cls(previous)) if previous else None
            follow = successors.get(previous) if previous else None
            rows.append(
                (
                    (words[w] + 0.5) / (total + 0.5 * vocabulary),
                    inside,
                    base,
                    1.0 if row else 0.0,
                    row[k] / after_class[cls(previous)] if row else 0.0,
                    1.0 if follow else 0.0,
                    follow[w] / after_word[previous] if follow else 0.0,
                )
            )
    unigram, inside, base, has_row, moved, has_follow, followed = numpy.array(rows).T
    bits = lambda p: float(-numpy.log2(p).mean())
    backoff = lambda mu: numpy.where(has_row > 0, mu * moved + (1 - mu) * base, base) * inside
    mu = min(GRID, key=lambda m: bits(backoff(m)))
    best = backoff(mu)
    word_bigram = min(bits(numpy.where((has_follow > 0) & (lam > 0), lam * followed + (1 - lam) * best, best)) for lam in GRID)
    return bits(unigram), bits(best), word_bigram


def word_gain(lines: list[Line], cls=ends) -> float:
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, class_bigram, word_bigram = gain(train, test, cls)
    return class_bigram - word_bigram


def shape_pairs(lines: list[Line]) -> dict[str, str]:
    """
    Signs paired by shape: x and y are one sign when each is the other's best swap. The score of a swap is the
    number of word tokens that stay a word of the text when x is replaced by y at one place, over the tokens of
    the rarer sign. A sign gets one partner at most; the pairing is repeated on the merged text among the signs
    still single until no pair is added. Uses the counts of words only, never their order.
    """
    pairs = {}
    for _ in range(ROUNDS):
        types = Counter(tuple(pairs.get(g, g) for g in w) for line in lines for w in line)
        holes = defaultdict(Counter)
        signs = Counter()
        for word, count in types.items():
            for i, sign in enumerate(word):
                if sign not in pairs:
                    holes[word[:i], word[i + 1 :]][sign] += count
                    signs[sign] += count
        swaps = Counter()
        for filled in holes.values():
            if len(filled) > 1:
                items = sorted(filled.items())
                for i, (x, cx) in enumerate(items):
                    for y, cy in items[i + 1 :]:
                        swaps[x, y] += min(cx, cy)
        score = defaultdict(dict)
        for (x, y), shared in swaps.items():
            value = shared / min(signs[x], signs[y])
            score[x][y] = value
            score[y][x] = value
        best = {x: max(others, key=lambda y: (others[y], y)) for x, others in score.items()}
        found = {x: min(x, y) for x, y in best.items() if best.get(y) == x}
        if not found:
            break
        pairs |= found
    return pairs


def merged(lines: list[Line], pairs: dict[str, str]) -> list[Line]:
    return [[tuple(pairs.get(g, g) for g in w) for w in line] for line in lines]


def beyond_seam(lines: list[Line], gap: int, rng: random.Random, shuffles: int = 20) -> float:
    """
    Millibits the sign before the last of a word tells about the second sign of the word `gap` places later,
    given the last sign of the one and the first sign of the other, above re-pairing inside every such seam.
    """
    strata = defaultdict(lambda: ([], []))
    for line in lines:
        for a, b in zip(line, line[gap:]):
            if len(a) > 1 and len(b) > 1:
                xs, ys = strata[a[-1], b[0]]
                xs.append(a[-2])
                ys.append(b[1])
    total = sum(len(xs) for xs, _ in strata.values())
    if not total:
        return 0.0

    def information(shuffle: bool) -> float:
        bits = 0.0
        for xs, ys in strata.values():
            n = len(xs)
            if n < 2:
                continue
            ys = rng.sample(ys, n) if shuffle else ys
            left = Counter(xs)
            right = Counter(ys)
            bits += sum(c * math.log2(c * n / (left[x] * right[y])) for (x, y), c in Counter(zip(xs, ys)).items())
        return bits / total

    return 1000 * (information(False) - statistics.fmean(information(True) for _ in range(shuffles)))


def planted(words: list, share: float, rng: random.Random) -> list:
    """
    A list without order (independent draws from the words); after a word its fixed partner with probability `share`.
    """
    partner = {}
    out = [rng.choice(words)]
    while len(out) < len(words):
        previous = out[-1]
        if rng.random() < share:
            if previous not in partner:
                partner[previous] = rng.choice(words)
            out.append(partner[previous])
        else:
            out.append(rng.choice(words))
    return out


def two_apart(lines: list[Line]) -> list[Line]:
    return [part for line in lines for part in (line[0::2], line[1::2]) if part]


def order_measures(lines: list[Line], rng: random.Random, control: bool, letter: dict | None = None) -> dict[str, float]:
    pairs = shape_pairs(lines)
    joined = merged(lines, pairs)
    values = {
        "gain": word_gain(lines),
        "merged gain": word_gain(joined),
        "beyond seam": beyond_seam(lines, 1, rng),
        "signs": len({g for line in lines for w in line for g in w}),
        "pairs": len(pairs) // 2,
        "types": len({w for line in lines for w in line}),
        "merged types": len({w for line in joined for w in line}),
    }
    if letter:
        values["right pairs"] = sum(letter[x] == letter[y] for x, y in pairs.items() if x != y) / max(len(pairs) // 2, 1)
    if control:
        values |= {"gain, two apart": word_gain(two_apart(lines)), "merged gain, two apart": word_gain(two_apart(joined)), "beyond seam, two apart": beyond_seam(lines, 2, rng)}
    return values


def order_text(job: tuple[str, int, bool]) -> tuple | None:
    name, size, plants = job
    words = [tuple(w) for w in read_text(name)[:size]]
    if len(words) < size:
        return None
    out = {}
    for script, share in FREE.items():
        conditions = {"text": words}
        if plants:
            rng = random.Random(f"{name}{size}")
            conditions["list"] = planted(words, 0.0, rng)
            for strength in PLANTS:
                conditions[f"planted {strength}"] = planted(words, strength, rng)
        for condition, source in conditions.items():
            rng = random.Random(f"{name}{script}{condition}")
            written = write_variants(source, 0, False, False, share, rng)
            lines = [written[i : i + 10] for i in range(0, len(written), 10)]
            letter = {}
            if share:
                for plain, shaped in zip(source, written):
                    letter.update(zip(shaped, plain))
            out[script, condition] = order_measures(lines, rng, condition == "text", letter)
    return name, size, out


def order_hand(hand: str) -> tuple[str, dict]:
    pages = label_pages.read()
    lines = [line.words for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and line.words]
    words = [w for line in lines for w in line]
    rng = random.Random(f"hand {hand}")

    def relined(stream: list[Word]) -> list[Line]:
        feed = iter(stream)
        return [[next(feed) for _ in line] for line in lines]

    out = {"text": [order_measures(lines, rng, True)]}
    out["text"][0]["gain, Voynich class"] = word_gain([["".join(w) for w in line] for line in lines], voynich_class)
    out["shuffled in line"] = [order_measures([rng.sample(line, len(line)) for line in lines], rng, True) for _ in range(6)]
    out["list"] = [order_measures(relined(planted(words, 0.0, rng)), rng, False) for _ in range(6)]
    for strength in PLANTS + (0.1, 0.05):
        out[f"planted {strength}"] = [order_measures(relined(planted(words, strength, rng)), rng, False) for _ in range(3)]
    return hand, out


def order() -> None:
    """
    Question 1: a measure of word order that keeps seeing in a script with free shapes, and Voynich under it.
    """
    names = first_texts(250_000)[::2]
    jobs = [(name, size, i % 3 == 0) for size in SIZES for i, name in enumerate(names)]
    with Pool(4) as pool:
        texts = [r for r in pool.imap_unordered(order_text, jobs) if r]
        hands = dict(pool.map(order_hand, ("1", "2", "3")))
    (SCRATCH / "order.json").write_text(json.dumps({"texts": [(n, s, {"|".join(k): v for k, v in o.items()}) for n, s, o in texts], "hands": hands}))

    table = ["question\ttext\twords\tscript\tcondition\tgain\tmerged gain\tbeyond seam\tgain two apart\tmerged gain two apart\tbeyond seam two apart"]
    spread = lambda values: f"{sorted(values)[len(values) // 20]:7.3f} {statistics.median(values):7.3f} {sorted(values)[-len(values) // 20 - 1]:7.3f}"
    for size in SIZES:
        mine = [(n, o) for n, s, o in texts if s == size]
        print(f"\n  {size} words, lines of 10; {len(mine)} texts ({sum('list' in {c for _, c in o} for _, o in mine)} with list and plants); 5 % / median / 95 % over texts")
        print(f"   {'script':<12}{'condition':<14}{'gain':>24}{'merged gain':>26}{'beyond seam (mbit)':>28}   signs pairs right  types -> merged")
        limits = {}
        for script in FREE:
            for condition in ("list", "planted 0.2", "planted 0.5", "text"):
                rows = [(n, o[script, condition]) for n, o in mine if (script, condition) in o]
                for n, v in rows:
                    table.append(f"order\t{n}\t{size}\t{script}\t{condition}\t{v['gain']:.4f}\t{v['merged gain']:.4f}\t{v['beyond seam']:.1f}\t" + "\t".join(f"{v[k]:.4f}" if k in v else "" for k in ("gain, two apart", "merged gain, two apart", "beyond seam, two apart")))
                cells = "".join(f"{spread([v[m] for _, v in rows]):>26}" for m in ("gain", "merged gain", "beyond seam"))
                right = statistics.median(v.get("right pairs", math.nan) for _, v in rows)
                print(f"   {script:<12}{condition:<14}{cells}   {statistics.median(v['signs'] for _, v in rows):>4.0f} {statistics.median(v['pairs'] for _, v in rows):>4.0f} {right:>5.2f} {statistics.median(v['types'] for _, v in rows):>6.0f} -> {statistics.median(v['merged types'] for _, v in rows):.0f}")
                if condition == "list":
                    limits[script] = {m: max(v[m] for _, v in rows) for m in ("gain", "merged gain", "beyond seam")}
                else:
                    seen = "  ".join(f"{m} {sum(v[m] > limits[script][m] for _, v in rows)}/{len(rows)}" for m in ("gain", "merged gain", "beyond seam"))
                    print(f"   {'':<26}above the highest list value ({', '.join(f'{limits[script][m]:.3f}' for m in limits[script])}): {seen}; gain above 0.025: {sum(v['gain'] > 0.025 for _, v in rows)}, merged gain above 0.025: {sum(v['merged gain'] > 0.025 for _, v in rows)}")
            rows = [o[script, "text"] for _, o in mine]
            print(f"   {script:<12}{'text, 2 apart':<14}" + "".join(f"{spread([v[m] for v in rows]):>26}" for m in ("gain, two apart", "merged gain, two apart", "beyond seam, two apart")))
            print(f"   {'':<26}next word above two apart in: gain {sum(v['gain'] > v['gain, two apart'] + 0.01 for v in rows)}, merged gain {sum(v['merged gain'] > v['merged gain, two apart'] + 0.01 for v in rows)}, beyond seam {sum(v['beyond seam'] > v['beyond seam, two apart'] + 5 for v in rows)} of {len(rows)} (margins 0.01 bit and 5 mbit)")

    print("\n  Voynich, paragraph lines of one hand; mean (lowest .. highest) over repeats")
    print(f"   {'hand':<6}{'condition':<18}{'gain':>24}{'merged gain':>26}{'beyond seam (mbit)':>28}   signs pairs types -> merged")
    for hand, out in sorted(hands.items()):
        for condition, runs in out.items():
            cell = lambda m: f"{statistics.fmean(r[m] for r in runs):7.3f} ({min(r[m] for r in runs):.3f} .. {max(r[m] for r in runs):.3f})"
            print(f"   {hand:<6}{condition:<18}{cell('gain'):>24}{cell('merged gain'):>26}{cell('beyond seam'):>28}   {runs[0]['signs']:>4} {runs[0]['pairs']:>4} {runs[0]['types']:>6} -> {runs[0]['merged types']}")
            if "gain, two apart" in runs[0]:
                apart = lambda m: f"{statistics.fmean(r[m] for r in runs):7.3f} ({min(r[m] for r in runs):.3f} .. {max(r[m] for r in runs):.3f})"
                print(f"   {'':<6}{'  two apart':<18}{apart('gain, two apart'):>24}{apart('merged gain, two apart'):>26}{apart('beyond seam, two apart'):>28}")
            for r in runs:
                table.append(f"order\tVoynich hand {hand}\t\traw\t{condition}\t{r['gain']:.4f}\t{r['merged gain']:.4f}\t{r['beyond seam']:.1f}\t" + "\t".join(f"{r[k]:.4f}" if k in r else "" for k in ("gain, two apart", "merged gain, two apart", "beyond seam, two apart")))
        print(f"   {hand:<6}gain with the class of lm_gain.py (as in facts.py): {out['text'][0]['gain, Voynich class']:.3f}")
        pages = label_pages.read()
        lines = [line.words for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and line.words]
        pairs = shape_pairs(lines)
        print(f"   {hand:<6}signs paired by shape: " + ", ".join(f"{x}={y}" for x, y in sorted(pairs.items()) if x != y))
    save(table)


def seam_hand(hand: str) -> tuple[str, float, float, list[float]]:
    pages = label_pages.read()
    lines = [line.words for page in pages.values() if page.hand == hand for line in page.lines if line.kind.startswith("P") and line.words]
    rng = random.Random(f"seam {hand}")
    mixed = [beyond_seam([rng.sample(line, len(line)) for line in lines], 1, rng, 10) for _ in range(60)]
    return hand, beyond_seam(lines, 1, rng), beyond_seam(lines, 2, rng), mixed


def seam() -> None:
    """
    Question 1, the sign-level measure on Voynich against 60 shuffles of the words inside every line.
    """
    with Pool(3) as pool:
        rows = pool.map(seam_hand, ("1", "2", "3"))
    print("\n  beyond seam (mbit): the hand, two apart, 60 shuffles inside the line (mean, sd, highest), shuffles at least as high as the text")
    for hand, text, apart, mixed in rows:
        print(f"   hand {hand}: {text:6.1f}   two apart {apart:6.1f}   shuffled {statistics.fmean(mixed):6.1f} sd {statistics.pstdev(mixed):.1f} highest {max(mixed):.1f}   {sum(m >= text for m in mixed)} of {len(mixed)}")
    save(["question\thand\tbeyond seam\ttwo apart\tshuffled mean\tshuffled sd\tshuffled highest"] + [f"seam\t{hand}\t{text:.1f}\t{apart:.1f}\t{statistics.fmean(mixed):.1f}\t{statistics.pstdev(mixed):.1f}\t{max(mixed):.1f}" for hand, text, apart, mixed in rows])


def construction(script: str) -> tuple[str, ...]:
    """
    Facts that a script of the two sieves passes (or fails) because of how it is built.
    """
    built = ()
    if "positional" in script or "final" in script:
        built += RIGID
    if script.startswith("list"):
        built += LISTED
    if "soft seam" in script:
        built += SEAMED
    if "variants" in script and not script.startswith("list"):
        built += BLIND
    return built


def fair() -> None:
    """
    Question 2: the script sieves counted over the facts that neither cannot hold nor follow from the construction.
    """
    ranges = {f.name: (f.low, f.high) for f in FACTS}
    table = ["question\tsieve\tscript\tfacts left\tmedian\tbest\tbest text\tmedian share\tfacts by construction passed (median)\tall 18: median\tall 18: best"]
    for sieve in ("variant_script_sieve", "seam_script_sieve"):
        with open(f"{sieve}.tsv") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        scripts = list(dict.fromkeys(row["script"] for row in rows))
        print(f"\n  {sieve}: {len({row['text'] for row in rows})} texts; facts left after taking out the impossible and the built-in ones")
        print(f"   {'script':<58}{'left':>5}{'median':>8}{'best':>6}{'share':>7}{'built-in passed':>17}{'of 18: median / best':>22}")
        for script in scripts:
            built = construction(script)
            left = [f for f in GENERAL if f not in IMPOSSIBLE and f not in built]
            mine = [row for row in rows if row["script"] == script]
            inside = lambda row, f: ranges[f][0] <= float(row[f]) <= ranges[f][1]
            counts = sorted((sum(inside(row, f) for f in left), row["text"]) for row in mine)
            given = statistics.median(sum(inside(row, f) for f in built) for row in mine)
            everything = [int(row["passed"]) for row in mine]
            median = statistics.median(c for c, _ in counts)
            print(f"   {script:<58}{len(left):>5}{median:>8}{counts[-1][0]:>6}{median / len(left):>7.2f}{f'{given:g} of {len(built)}':>17}{f'{statistics.median(everything):g} / {max(everything)}':>22}   {counts[-1][1][:30]}")
            table.append(f"fair\t{sieve}\t{script}\t{len(left)}\t{median}\t{counts[-1][0]}\t{counts[-1][1]}\t{median / len(left):.3f}\t{given}\t{statistics.median(everything)}\t{max(everything)}")
        common = [f for f in GENERAL if f not in IMPOSSIBLE + RIGID + LISTED + SEAMED]
        print(f"   over the {len(common)} facts that no script of either sieve gets from its construction:")
        for script in scripts:
            mine = [row for row in rows if row["script"] == script]
            counts = [sum(ranges[f][0] <= float(row[f]) <= ranges[f][1] for f in common) for row in mine]
            often = Counter(f for row in mine for f in common if ranges[f][0] <= float(row[f]) <= ranges[f][1])
            print(f"   {script:<58}median {statistics.median(counts):>4}, best {max(counts):>2};  in more than half of the texts: {', '.join(f for f in common if often[f] > len(mine) / 2)}")
            table.append(f"fair, common {len(common)} facts\t{sieve}\t{script}\t{len(common)}\t{statistics.median(counts)}\t{max(counts)}\t\t{statistics.median(counts) / len(common):.3f}\t\t\t")
    save(table)


def neighbour_script(words: list[Word], classes: int, positional: bool, shapes: int, direction: str, bands: bool) -> list[Word]:
    """
    Letters share `classes` signs (0 = none shared); a sign has `shapes` shapes and the class of the previous
    or the next letter of the word picks one. Without `bands` the class is the number of the neighbouring sign
    modulo `shapes` (the shape follows from what is written); with `bands` the classes are bands of letters by
    frequency (with shared signs the shape then tells letters of one sign apart).
    """
    counts = Counter(c for w in words for c in w)
    letters = [c for c, _ in counts.most_common()]
    sign = {c: (i % classes if classes else i) for i, c in enumerate(letters)}
    group = {c: sign[c] % max(shapes, 1) for c in letters}
    if bands and shapes:
        total = sum(counts.values())
        running = 0
        for c in letters:
            group[c] = min(shapes * running // total, shapes - 1)
            running += counts[c]
    names = {}
    out = []
    for word in words:
        signs = []
        for position, letter in enumerate(word):
            place = "m"
            if positional:
                place = "f" if position == len(word) - 1 else "i" if position == 0 else "m"
            other = position - 1 if direction == "previous" else position + 1
            shape = group[word[other]] if shapes and 0 <= other < len(word) else 0
            signs.append(names.setdefault((sign[letter], place, shape), chr(0x4E00 + len(names))))
        out.append(tuple(signs))
    return out


def bits_per_sign(words: list[Word]) -> float:
    """
    The "bits_per_glyph" of forward.fingerprint: entropy of a sign given the sign before it, word gaps included.
    """
    stream = ["#"]
    for word in words[:9_000]:
        stream.extend(word)
        stream.append("#")
    pairs = Counter(zip(stream, stream[1:]))
    previous = Counter(stream[:-1])
    n = len(stream) - 1
    return -sum(c / n * math.log2(c / previous[a]) for (a, _), c in pairs.items())


def neighbour_scripts() -> dict[str, tuple]:
    scripts = {}
    for classes in (0, 8, 5):
        for positional in (False, True):
            base = ("own signs" if not classes else f"{classes} signs") + (" + positional" if positional else "")
            scripts[base] = (classes, positional, 0, "previous", False)
            for shapes in (2, 3):
                for direction in ("previous", "next"):
                    for bands in (False, True):
                        scripts[f"{base} + {shapes} shapes by {direction} ({'band' if bands else 'sign'})"] = (classes, positional, shapes, direction, bands)
    return scripts


def neighbour_bits(name: str) -> tuple[str, dict] | None:
    words = [tuple(w) for w in read_text(name)[:23_000]]
    if len(words) < 23_000:
        return None
    return name, {script: bits_per_sign(neighbour_script(words, *settings)) for script, settings in neighbour_scripts().items()}


def neighbour_sieve(job: tuple[str, str]) -> tuple[str, str, dict]:
    name, script = job
    words = [tuple(w) for w in read_text(name)[:23_000]]
    written = neighbour_script(words, *neighbour_scripts()[script])
    lines = [written[i : i + 10] for i in range(0, len(written), 10)]
    return name, script, {fact: value for fact, (value, _) in measure([lines[i : i + 8] for i in range(0, len(lines), 8)]).items()}


def neighbour() -> None:
    """
    Question 3: shapes picked by the neighbouring letter inside the word; bits per sign and the sieve.
    Sieve results are kept in SCRATCH and only the missing ones are computed.
    """
    names = first_texts(250_000)[::2]
    with Pool(4) as pool:
        bits = dict(r for r in pool.imap_unordered(neighbour_bits, names) if r)
    scripts = neighbour_scripts()
    medians = {s: statistics.median(b[s] for b in bits.values()) for s in scripts}
    table = ["question\tscript\ttexts\tbits per sign: lowest\tmedian\ttexts inside 1.7-2.15\tfacts left\tpassed: median\tbest\tbest text"]
    print(f"\n  {len(bits)} texts (first long text of every second language group), 23 000 words; bits per sign (Voynich 1.7-2.15)")
    print(f"   {'script':<52}{'lowest':>8}{'median':>8}{'inside':>8}")
    for script in scripts:
        values = [b[script] for b in bits.values()]
        print(f"   {script:<52}{min(values):>8.2f}{medians[script]:>8.2f}{sum(1.7 <= v <= 2.15 for v in values):>8}")

    shaped = sorted((s for s in scripts if "shapes" in s), key=medians.get)
    chosen = shaped[:1] + [next(s for s in shaped if s.startswith("own signs")), shaped[0].split(" + 2 shapes")[0].split(" + 3 shapes")[0]]
    cache = SCRATCH / "neighbour_sieve.json"
    done = {(n, s): r for n, s, r in json.loads(cache.read_text())} if cache.exists() else {}
    with Pool(4) as pool:
        for n, s, r in pool.imap_unordered(neighbour_sieve, [(name, script) for name in bits for script in chosen if (name, script) not in done]):
            done[n, s] = r
    cache.write_text(json.dumps([(n, s, r) for (n, s), r in done.items()]))
    ranges = {f.name: (f.low, f.high) for f in FACTS}
    inside = lambda r, f: ranges[f][0] <= r[f] <= ranges[f][1]
    complete = [s for s in scripts if all((name, s) in done for name in bits)]
    print(f"\n  the whole sieve for the scripts with the fewest bits; facts left = {len(GENERAL)} general ones without the ending climate and, for positional shapes, without positional rigidity")
    for script in complete:
        built = IMPOSSIBLE + (RIGID if "positional" in script else ())
        left = [f for f in GENERAL if f not in built]
        mine = {name: done[name, script] for name in bits}
        counts = sorted((sum(inside(r, f) for f in left), n) for n, r in mine.items())
        low = [n for n, r in mine.items() if inside(r, "bits per glyph")]
        often = Counter(f for r in mine.values() for f in left if inside(r, f))
        print(f"   {script}: {len(left)} facts left; passed median {statistics.median(c for c, _ in counts)}, best {counts[-1][0]} ({counts[-1][1][:36]}); bits per sign inside the range in {len(low)} texts")
        print(f"      passed in more than half of the texts: {', '.join(f for f in left if often[f] > len(mine) / 2)}")
        for n in low:
            print(f"      {n[:44]:<46}bits {mine[n]['bits per glyph']:.2f}, passed {sum(inside(mine[n], f) for f in left)} of {len(left)}: {', '.join(f for f in left if inside(mine[n], f))}")
        table.append(f"neighbour\t{script}\t{len(mine)}\t{min(b[script] for b in bits.values()):.3f}\t{medians[script]:.3f}\t{len(low)}\t{len(left)}\t{statistics.median(c for c, _ in counts)}\t{counts[-1][0]}\t{counts[-1][1]}")
    for script in scripts:
        if script not in complete:
            values = [b[script] for b in bits.values()]
            table.append(f"neighbour\t{script}\t{len(values)}\t{min(values):.3f}\t{medians[script]:.3f}\t{sum(1.7 <= v <= 2.15 for v in values)}\t\t\t\t")
    save(table)


def in_blocks(words: list, size: int, rng: random.Random) -> list:
    return [w for i in range(0, len(words), size) for w in rng.sample(words[i : i + size], len(words[i : i + size]))]


def blocks_job(job: tuple[str, int]) -> tuple | None:
    """
    keyword_cipher.run over a list shuffled in blocks of `size`: its own shuffling is switched off by the
    "ordered" mend (which is "+ line end" without shuffling) and it reads the words already shuffled.
    """
    name, size = job
    if not Path(f"period/{name}.txt").exists():
        return None
    words = [w for w in read_text(name) if w][:WORDS]
    listed = in_blocks(words, size, random.Random(f"{name}{size}"))
    keyword_cipher.read_text = lambda _: listed
    result = keyword_cipher.run((name, "two+last", "ordered, all words"))
    if result is None:
        return None
    _, _, _, passed, failed, values = result
    return name, size, passed, failed, values, adjacent(words[:OUTPUT], 200, 0, 20), adjacent(listed[:OUTPUT], 200, 0, 20)


def blocks() -> None:
    """
    Question 4: the head cipher over a list shuffled in blocks of 300, 100 and 50 words.
    """
    usual = first_texts(400_000)[:: keyword_cipher.STEP]
    with open("burst_scan.tsv") as handle:
        scan = sorted(csv.DictReader(handle, delimiter="\t"), key=lambda row: -float(row["bursts"]))
    bursty = [row["text"] for row in scan[: keyword_cipher.BURSTY]]
    jobs = [(name, size) for name in usual for size in BLOCKS] + [(name, size) for name in bursty for size in BLOCKS[1:] if name not in usual]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(blocks_job, jobs) if r]
    (SCRATCH / "blocks.json").write_text(json.dumps(rows))
    bursts = "frequent words in bursts"
    table = ["question\tset\ttext\tblock\tpassed of 21\tbursts: plaintext\tplain list\tcipher\tfailed"]
    for title, names in (("first text of every fifth language group", usual), ("texts with the strongest bursts", bursty)):
        print(f"\n  {title}; cipher two+last, the ending does not look across the line end; Voynich range of bursts 1.25-2")
        for size in BLOCKS:
            mine = sorted((r for r in rows if r[0] in names and r[1] == size), key=lambda r: -r[2])
            if not mine:
                continue
            often = Counter(f for r in mine for f in r[3])
            print(f"   blocks of {size}: {len(mine)} texts; passed median {statistics.median(r[2] for r in mine)}, best {mine[0][2]} ({mine[0][0][:30]}; fails: {', '.join(mine[0][3])})")
            print(f"      bursts inside the range: plaintext {sum(1.25 <= r[5] <= 2 for r in mine)}, plain list {sum(1.25 <= r[6] <= 2 for r in mine)}, cipher {sum(1.25 <= r[4][bursts] <= 2 for r in mine)} of {len(mine)}; medians {statistics.median(r[5] for r in mine):.2f} -> {statistics.median(r[6] for r in mine):.2f} -> {statistics.median(r[4][bursts] for r in mine):.2f}")
            print(f"      word gain median {statistics.median(r[4]['word-bigram gain (bits)'] for r in mine):.3f}, highest {max(r[4]['word-bigram gain (bits)'] for r in mine):.3f}; top-10 coverage median {statistics.median(r[4]['top-10 word coverage'] for r in mine):.3f}")
            print(f"      failed in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")
            for r in mine:
                table.append(f"blocks\t{title}\t{r[0]}\t{size}\t{r[2]}\t{r[5]:.3f}\t{r[6]:.3f}\t{r[4][bursts]:.3f}\t{', '.join(r[3])}")
        for name in names:
            mine = {r[1]: r for r in rows if r[0] == name}
            if mine:
                print(f"      {name[:44]:<46}" + "   ".join(f"{size}: {mine[size][2]:>2} ({mine[size][5]:.2f} -> {mine[size][6]:.2f} -> {mine[size][4][bursts]:.2f})" for size in BLOCKS if size in mine))
    save(table)


def head_cipher(words: list[str], rng: random.Random, choices: int, lean: float, with_prefix: bool) -> dict[str, list]:
    """
    The cipher "two+last" of keyword_cipher.write with the line-end mend, returning the text after every step:
    the plaintext, the merged word (cores and class of ending), the word with the first ending of its class,
    the word with the free ending, and the lines with the prefix at the seam. `choices` is the number of endings
    per class, `lean` multiplies the weight of every further ending of a class.
    """
    template = voynich_paragraphs("B")
    parts = Counter()
    endings = Counter()
    for w in (w for p in template for line in p for w in line):
        _, core, ending = split(w)
        parts[core] += 1
        endings[ending] += 1
    cores = [c for c, _ in parts.most_common(60)]
    ends_ = [e for e, _ in endings.most_common()]

    units = [unit for w in words for unit in cut(w, "two+last")]
    left = rank([u[0] for u in units])
    right = rank([u[1] for u in units])
    extra = rank([c for u in units for c in u[2:]])
    lift = boundary_lift(template)
    chosen = [cores[left[u[0]] % len(cores)] + tuple(g for c in u[2:] for g in (cores[extra[c] % len(cores)] or ("e",))) for u in units]

    out = []
    fixed = []
    taste = {}
    for i, unit in enumerate(units[:OUTPUT]):
        core = chosen[i]
        position = right[unit[1]]
        if i % SHEET == 0:
            taste = {e: math.exp(rng.gauss(0, TASTE)) for e in ends_}
        following = chosen[i + 1] if i + 1 < len(chosen) and i % LINE != LINE - 1 else ()
        start = split_prefix(following)[1][:1] or ("^",)
        options = [ends_[(position % CLASSES) + CLASSES * k] for k in range(choices) if (position % CLASSES) + CLASSES * k < len(ends_)]
        weights = [lean**k * taste[e] * lift.get(((e or core or ("o",))[-1], start[0]), 0.2) ** BETA for k, e in enumerate(options)]
        word = core + rng.choices(options, weights=weights)[0]
        out.append(word if word else ("o",))
        fixed.append(core + options[0] or ("o",))

    prefixes = prefix_table(template)
    lines = [prefixed(out[i : i + LINE], prefixes, rng) if with_prefix else out[i : i + LINE] for i in range(0, len(out), LINE)]
    return {
        "plaintext": words[:OUTPUT],
        "merged word": [(chosen[i], right[u[1]] % CLASSES) for i, u in enumerate(units[:OUTPUT])],
        "first ending of the class": fixed,
        "free ending": out,
        "prefix at the seam": [w for line in lines for w in line],
        "lines": lines,
    }


def top10(words: list) -> float:
    words = words[:12_000]
    return sum(c for _, c in Counter(words).most_common(10)) / len(words)


VARIANTS = {
    "as in keyword_cipher": (CHOICES, 1.0, True, True),
    "every further ending at half weight": (CHOICES, 0.5, True, False),
    "every further ending at a fifth": (CHOICES, 0.2, True, True),
    "two endings per class": (2, 1.0, True, True),
    "one ending per class": (1, 1.0, True, True),
    "free ending, no prefix": (CHOICES, 1.0, False, False),
}


def coverage_job(job: tuple[str, str]) -> tuple | None:
    name, variant = job
    words = [w for w in read_text(name) if w][:WORDS]
    if len(words) < OUTPUT:
        return None
    rng = random.Random(f"{name}{variant}")
    stages = head_cipher(in_blocks(words, 100, rng), rng, *VARIANTS[variant][:3])
    lines = stages.pop("lines")
    values = {}
    failed = []
    context = Context([lines[i : i + 8] for i in range(0, len(lines), 8)])
    for fact in FACTS if VARIANTS[variant][3] else [f for f in FACTS if f.name == "top-10 word coverage"]:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)
    plain = Counter(words[:12_000]).most_common(10)
    spelled = defaultdict(Counter)
    for w, written in zip(stages["plaintext"][:12_000], stages["prefix at the seam"]):
        spelled[w][written] += 1
    forms = statistics.fmean(len(spelled[w]) for w, _ in plain)
    largest = statistics.fmean(max(spelled[w].values()) / sum(spelled[w].values()) for w, _ in plain)
    return name, variant, {stage: top10(stream) for stage, stream in stages.items()}, len(FACTS) - len(failed), failed, values, forms, largest


def coverage() -> None:
    """
    Question 5: where the head cipher loses the top-10 coverage, and what a less free ending costs.
    """
    names = first_texts(400_000)[:: keyword_cipher.STEP]
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(coverage_job, [(name, variant) for name in names for variant in VARIANTS]) if r]
    (SCRATCH / "coverage.json").write_text(json.dumps(rows))
    stages = ("plaintext", "merged word", "first ending of the class", "free ending", "prefix at the seam")
    watched = ("top-10 word coverage", "word-bigram gain (bits)", "coupling inside line (mbit)", "word boundary coupling", "word entropy (bits)", "hapax share", "frequent words in bursts")
    table = ["question\tvariant\ttext\t" + "\t".join(stages) + "\tpassed of 21\t" + "\t".join(watched) + "\tfailed"]
    print(f"\n  {len(names)} texts, list in blocks of 100; top-10 coverage (first 12 000 words; Voynich 0.18-0.28) after every step, median (lowest .. highest)")
    for variant in VARIANTS:
        mine = [r for r in rows if r[1] == variant]
        print(f"\n   {variant}: {len(mine)} texts")
        print("      " + "  ->  ".join(f"{stage} {statistics.median(r[2][stage] for r in mine):.3f} ({min(r[2][stage] for r in mine):.3f} .. {max(r[2][stage] for r in mine):.3f})" for stage in stages))
        print(f"      a top-10 plaintext word is written in {statistics.median(r[6] for r in mine):.1f} forms, its commonest form takes {statistics.median(r[7] for r in mine):.2f} of it")
        if not VARIANTS[variant][3]:
            continue
        often = Counter(f for r in mine for f in r[4])
        print(f"      facts passed median {statistics.median(r[3] for r in mine)}, best {max(r[3] for r in mine)}; coverage inside the range in {sum(0.18 <= r[5][watched[0]] <= 0.28 for r in mine)}; " + ", ".join(f"{w} {statistics.median(r[5][w] for r in mine):.3f}" for w in watched[1:]))
        print(f"      failed in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")
        for r in [r for r in mine if VARIANTS[variant][3]]:
            table.append(f"coverage\t{variant}\t{r[0]}\t" + "\t".join(f"{r[2][s]:.4f}" for s in stages) + f"\t{r[3]}\t" + "\t".join(f"{r[5][w]:.4f}" for w in watched) + f"\t{', '.join(r[4])}")
    template = voynich_paragraphs("B")
    stream = [w for p in template for line in p for w in line]
    print(f"\n   Voynich B: top-10 coverage {top10(stream):.3f}; without the prefix before k and p {top10([split_prefix(w)[1] for w in stream]):.3f}; cores alone (prefix and ending cut off) {top10([split(w)[1] for w in stream]):.3f}")
    save(table)


def save(table: list[str]) -> None:
    """
    Writes the rows of one question to SCRATCH and joins the tables of all questions into todo_scripts.tsv.
    """
    question = table[1].split("\t")[0].split(",")[0]
    (SCRATCH / f"{question}.tsv").write_text("\n".join(table) + "\n")
    Path("todo_scripts.tsv").write_text("".join(path.read_text() for path in sorted(SCRATCH.glob("*.tsv"))))


if __name__ == "__main__":
    main()
