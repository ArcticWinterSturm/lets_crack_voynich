"""
Are two similar neighbours of a line one piece of open text enciphered under a wheel turned a little between the
words? Then the swaps of units between them sit on fixed steps along the row of seventeen (o = place 1, l d r k t =
2, 3, 4, 7, 11; t <-> k is a step of 4); the alternative (Timm and Schinner, self-citation) is a scribe copying the
word beside him with a change that knows nothing of the row.

RemoteFox, 31 Oct 2026 (f58r.23-24, f85r1.8): "po slove s t casto nasleduje slovo s k, ala otar okar, chotar okeal
... je to toho plny"; "za t je prostě k slovo v jiném tvaru, ale divně podobné". The controller's reading of it
(confirmed by him): the swaps between similar neighbours sit on fixed steps of the row, not at random. Prescribed by
the controller: neighbours in a line, similar by an alignment of units, swaps -> shifts along the row mod 17, their
distribution and its concentration; nulls (a) similar pairs of the same page that are not neighbours and (b) the
words shuffled; a planted text with a fixed step and one with random swaps. Added by the agent (axes, not fixed
choices): what "similar" is, the place of a letter with two places, the seam kept in null (a), the plant's shape.

Reading  box.sources under the battery's transcription and alphabet (his readings where he made them: f49v, f58r,
         f66r; ZL through the canon elsewhere), paragraph text (kind P), every reading of a word (alternatives by
         occurrence: a pair takes the two readings that align with the fewest edits, the canonical order breaking
         ties); a reading with an unread glyph (?) is left out.
Row      the places of the row from box.sources.wheel.row(): o 1, l 2, d 3, r 4, v 5, x 6, k 7, m 8, f and p 9
         (one place, canon point 5), t 11, y 15, e 16; r stands also at place 12, read doubtfully (r?) in all four
         turns of the row, and takes its sure place 4. Units off the row (q, s, i, n, the a family) give swaps
         without a shift, counted apart.
Similar  both words 3 units or more; Levenshtein on units at most 1 when the shorter word has 3 or 4 units, at most 2
         from 5; distance 0 under some pair of readings = the same word, not a pair. One optimal alignment (the
         diagonal first from the end) gives the swaps x -> y of the pair; shift = place(y) - place(x) mod 17
         (t -> k = 13, k -> t = 4).
Pairs    neighbours: two words next to each other in a line and in the same part of it (word.part), neither the
         first nor the last word of the line (the measuring rule: the edge words out).
Measures over the swaps on the row of all pairs: the distribution over the 17 shifts, its entropy H (bits), the
         share of the commonest shift, per shift the excess over null (a) in z. Deciding: the coherence kappa = the
         share of the commonest shift on the row of f57v minus its mean on PERMS rows with the 17 places dealt anew
         (f and p kept together): a fixed step puts many different pairs of letters on one shift, which only the
         true row does; one pair of letters swapped often (t -> k, or x -> e of a scribe's change) is as
         concentrated on any row and gives kappa about 0. z kappa = kappa of the neighbours against kappa of the
         draws of null (a) (the vocabulary's own coherence taken out). Beside them the share of pairs with two swaps
         or more on the row whose shifts are all equal (one turn moves every unit it moves by the same step), and
         z step: the largest per-shift excess against the largest of every null draw (the first deciding number,
         given up: NEG fails it, see TOOL_CHANGES).
Null (a) similar ordered pairs of the same page that are not neighbours, both words inside their lines, the seam of
         the second word kept (the word before it ends with the same unit as the first word): keeps the page, the
         vocabulary, the similarity and the seam, takes the order; drawn per page in the number of similar
         neighbour pairs of that page (NULL_A_DRAWS draws).
Null (b) box.control.seam_shuffle (words of the same first and last unit swapped within the page: keeps the seam and
         the page), NULL_B_DRAWS draws; beside it the controller's null, the inner words of a line shuffled (edges
         fixed, no seam).
Checks   the plant, built on the manuscript's words seam-shuffled within each page (the neighbour structure gone,
         the vocabulary and the seam kept): in PLANT_RATE of the inner neighbour slots the second word is the first
         word again with one swap (two from 5 units, half the time) of units on the row,
         POS  every swap a fixed step of +STEP along the row (k -> t, o -> v, d -> k, y -> l, e -> d ...): the
              commonest shift must be STEP with z kappa >= 2;
         NEG  every swap a unit drawn from the units of the text (Timm and Schinner): z kappa < 2.
         Both with local scribal errors after the plant (ERROR_RATE a unit: half a wrong unit, half a dropped one).
         PLANT_RATE is the controller's rough excess of similar neighbours over the shuffle (about 230 pairs in the
         book), so the plant is as strong as the effect would be if all of it were turns of the wheel.
What is merged  f and p share place 9 (a swap f <-> p is shift 0); nothing else.
Draws    one random stream per unit (a page, a null, a plant; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/neighbour_swap_steps.py [--transcription zl] [--alphabet rs_hook] > neighbour_swap_steps_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import math
import time
import random
import argparse
import statistics
import numpy as np
from box import result
from box import sources
from collections import Counter
from dataclasses import dataclass
from box.control import streams
from collections import defaultdict
from box.control.seam_shuffle import seam_shuffle

COST = "light"
SEED = 31
RING = 17
STEP = 4
MIN_UNITS = 3
LONG_UNITS = 5
NULL_A_DRAWS = 200
NULL_B_DRAWS = 40
PERMS = 200
PLANT_RATE = 0.012
ERROR_RATE = 0.04
SHOWN = 12
EXAMPLES = 3
READ_PAGES = ("f49v", "f58r", "f66r")
PREDICTION = """\
Prediction (written before the manuscript was measured):
  POS plant: the largest excess is shift 4, z step well over 2 (4 or more).
  NEG plant: no shift stands out, z step under 2.
  manuscript: similar neighbours above both nulls (b), as the controller's rough count; the shifts concentrated
  (t <-> k = 4 / 13 among the commonest) in the neighbours and in null (a) alike, because qot- / qok- and ot- /
  ok- are the same families of words all over a page: z step under 2 against null (a), "no".
Prediction for kappa (written before kappa was measured on anything; the shift table of the manuscript was known):
  POS z kappa 4 or more, NEG under 2; manuscript under 2 (its excesses over null (a) are scattered over shifts 1,
  11 and 0 made of different letters, t -> k under null (a)): "no"."""
TOOL_CHANGES = """\
Changes after a look at the manuscript (31 Oct 2026):
  1. The verdict rule. The first code said "holds" from z step 2; the manuscript came out at 2.1 to 2.6 (shift 11,
     not 4). The rule takes the battery's margin for the manuscript's deciding number as for a control's: "holds"
     from 2 + 2 sigma = 4, "weak" from 2 to 4, "no" under 2.
  2. The deciding number. z step passed NEG in the registered draw (1.0 to 1.4) but failed it in all five salts of
     the battery's repeat (2.15 to 8.37: random swaps weighted by the units' counts pile on a few pairs of letters,
     o -> y, l -> e, and any change of which letters are swapped shows as the excess of some shift). The control
     failed, so the tool changed, not the reading: kappa against permuted rows (Measures), z kappa against null
     (a). z step stays in the printout.
  3. Added to the printout only: the composition of every shift with |z| >= 2, the POS plant at a quarter of its
     strength (the resolution of the measure). The similarity, the nulls and the plants are as before the look."""

Units = tuple[str, ...]
Swap = tuple[str, str]
CACHE: dict[tuple[Units, Units], tuple[int, tuple[Swap, ...]] | None] = {}


def run(setting: sources.Sources) -> result.Result:
    """The battery: plants POS and NEG, the manuscript against nulls (a) and (b)."""
    found = analyse(setting)
    book, pos, neg = found["book"], found["pos"], found["neg"]
    passed = pos["top"] == STEP and pos["z kappa"] >= 2 and neg["z kappa"] < 2
    verdict = result.HOLDS if book["z kappa"] >= 2 + result.MARGIN else result.WEAK if book["z kappa"] >= 2 else result.NO
    numbers = (
        result.Number("similar neighbours", book["pairs"], "", "podobných sousedních dvojic uvnitř řádku"),
        result.Number("null b similar", found["null b"]["pairs"], "", "totéž v nule (b), šev a stránka drženy, průměr"),
        result.Number("z similar", found["null b"]["z pairs"], "", "z podobných sousedů proti nule (b)"),
        result.Number("swaps on row", book["swaps"], "", "záměn jednotek na řadě kola v sousedních dvojicích"),
        result.Number("H", book["H"], "bitu", "entropie posunů po řadě, sousedé"),
        result.Number("null a H", book["null H"], "bitu", "entropie posunů, nula (a), průměr"),
        result.Number("z H", book["z H"], "", "z úbytku entropie proti nule (a)"),
        result.Number("top share", book["top share"], "", f"podíl nejčastějšího posunu ({book['top']}), sousedé"),
        result.Number("null a top share", book["null top share"], "", "totéž, nula (a), průměr"),
        result.Number("kappa", book["kappa"], "", "koherence: podíl nejčastějšího posunu na řadě f57v minus na přeházených řadách"),
        result.Number("null a kappa", book["null kappa"], "", "totéž, nula (a), průměr"),
        result.Number("z kappa", book["z kappa"], "", "z koherence sousedů proti nule (a)"),
        result.Number("step", book["step"], "", "posun s největším přebytkem nad nulou (a)"),
        result.Number("z step", book["z step"], "", "z největšího přebytku posunu proti největším v nule (a); nespecifické, NEG ho neprojde"),
        result.Number("consistency", book["consistency"], "", "podíl dvojic se 2+ záměnami na řadě se všemi posuny stejnými"),
        result.Number("null a consistency", book["null consistency"], "", "totéž, nula (a)"),
        result.Number("t to k", book["t->k"], "", "záměn t → k (posun 13) v sousedech"),
        result.Number("null a t to k", book["null t->k"], "", "totéž, nula (a), průměr"),
        result.Number("pos z kappa", pos["z kappa"], "", f"kontrola POS: z koherence, nejčastější posun {pos['top']}"),
        result.Number("neg z kappa", neg["z kappa"], "", f"kontrola NEG: z koherence, nejčastější posun {neg['top']}"),
    )
    bounds = (
        result.bound("POS z kappa", pos["z kappa"], ">= 2", z=True, label="POS: zasazený krok +4 vyjde jako koherence nad nulou (a)"),
        result.bound("NEG z kappa", neg["z kappa"], "< 2", z=True, label="NEG: náhodné záměny nedají koherenci po řadě"),
    )
    what = (
        f"POS (soused = totéž slovo s 1–2 jednotkami posunutými o +{STEP} po řadě, {pos['planted']} dvojic, písařské chyby {result.czech(ERROR_RATE)}): "
        f"nejčastější posun {pos['top']}, z koherence {result.czech(pos['z kappa'])}; NEG (náhodné záměny, {neg['planted']} dvojic): z koherence {result.czech(neg['z kappa'])}"
        + (": prošla." if passed else ": neprošla.")
    )
    return result.Result(
        name="neighbour_swap_steps",
        title="Záměny mezi podobnými sousedy po řadě kola",
        question="Sedí záměny jednotek mezi podobnými sousedními slovy na pevné kroky po řadě kola (totéž slovo pod pootočeným kolem), nebo jsou bez vazby na řadu (opis s obměnou)?",
        sentence=(
            f"Podobných sousedů {book['pairs']} proti {result.czech(found['null b']['pairs'])} v nule (b) (z {result.czech(found['null b']['z pairs'])}); "
            f"z {book['swaps']} záměn na řadě je nejčastější posun {book['top']} ({result.czech(book['top share'])}, nula (a) {result.czech(book['null top share'])}), "
            f"H {result.czech(book['H'])} proti {result.czech(book['null H'])} bitu; koherence po řadě {result.czech(book['kappa'])} proti {result.czech(book['null kappa'])} v nule (a) (z {result.czech(book['z kappa'])}); t → k {book['t->k']} proti {result.czech(book['null t->k'])}."
        ),
        numbers=numbers,
        null=f"(a) podobné nesousední dvojice téže stránky s drženým švem, {NULL_A_DRAWS} losů po stránce; (b) seam_shuffle, {NULL_B_DRAWS} losů",
        check=result.Check(passed, what, bounds=bounds),
        verdict=verdict if passed else result.CHECK_FAILED,
        facts=(),
        reads="všechna čtení slova (dvojice čtení s nejmenší vzdáleností), text odstavců, jednotky kanonu; místa řady z box.sources.wheel",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet))


def analyse(setting: sources.Sources) -> dict:
    """The whole run as the printout shows it; returns the plants, the manuscript and null (b)."""
    started = time.time()
    text = setting.pages(kind="P")
    banner = sources.banner(text)
    print(banner)
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, every reading of a word\n")

    places, letters = row_places()
    print("row places:", " ".join(f"{u}={p}" for u, p in sorted(places.items(), key=lambda kv: (kv[1], kv[0]))))
    pages = load(text)
    frequencies = unit_frequencies(pages)
    print(f"pages {len(pages)}, words {sum(len(line) for page in pages for line in page.lines)}\n")
    print(PREDICTION)

    plants = {}
    for kind, rate in (("POS", PLANT_RATE), ("NEG", PLANT_RATE), ("POS/4", PLANT_RATE / 4)):
        planted, count = plant(pages, kind, rate, places, letters, frequencies)
        plants[kind] = measure(planted, f"plant {kind}", places)
        plants[kind]["planted"] = count
        print(f"\n== {'check' if kind != 'POS/4' else 'resolution (printout only)'} {kind}: {count} planted pairs ==")
        print_summary(plants[kind])
        if kind != "POS/4":
            print_shifts(plants[kind], places)

    print("\n== manuscript ==")
    book = measure(pages, "manuscript", places)
    print_summary(book)
    print_shifts(book, places)
    print_swaps(book, places)

    null_b = null_b_summary(pages, book, places)
    print("\n== nulls (b): similar neighbours of shuffled texts ==")
    for name, row in null_b["rows"].items():
        print(f"{name:28} similar {row['pairs']:8.1f} ± {row['sd pairs']:5.1f} (manuscript {book['pairs']}, z {row['z pairs']:+.1f}); "
              f"H {row['H']:.3f}; top share {row['top share']:.3f}; t->k {row['t->k']:.1f} (manuscript {book['t->k']})")

    print("\n== his read pages ==")
    for name in READ_PAGES:
        page = [p for p in pages if p.name == name]
        if not page:
            continue
        pairs = neighbour_pairs(page[0], similar_types(page[0]))
        shifts = Counter(s for pair in pairs for s in pair_shifts(pair.alignment, places))
        print(f"{name}: {len(pairs)} similar neighbour pairs, shifts {dict(shifts.most_common(5))}")
        for pair in pairs[:8]:
            print(f"   {pair.locus:10} {display(pair.alignment.first):12} {display(pair.alignment.second):12} {swaps_said(pair.alignment, places)}")

    print("\n" + TOOL_CHANGES)
    print(f"\nseconds {time.time() - started:.0f}")
    return {"book": book, "pos": plants["POS"], "neg": plants["NEG"], "null b": null_b["rows"]["seam_shuffle"], "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    return parser.parse_args()


def row_places() -> tuple[dict[str, int], dict[int, str]]:
    """
    The place (1 to 17) of every letter of the row and the letter of every place that has a sure one.

    Raises:
        ValueError: A letter with two sure places, or a turn of the row that is not 17 places long.
    """
    row = sources.wheel.row()
    if len(row) % RING:
        raise ValueError(f"the row has {len(row)} items, not a multiple of {RING}")

    sure = defaultdict(set)
    doubted = defaultdict(set)
    for index, item in enumerate(row):
        if item.kind != "mark" or len(item.text) != 1:
            continue
        (sure if not item.doubted else doubted)[item.text].add(index % RING + 1)
    places = {}
    for letter in sorted(set(sure) | set(doubted)):
        found = sure.get(letter) or doubted[letter]
        if len(found) > 1:
            raise ValueError(f"letter {letter} has the places {sorted(found)} on the row")
        places[letter] = found.pop()
    letters = {}
    for letter, place in sorted(places.items()):
        letters.setdefault(place, letter)
    return places, letters


def load(text) -> list[PageText]:
    """The paragraph lines of every page as tokens: the readings without an unread glyph, the part, the locus."""
    pages = []
    for page in text:
        lines = []
        for line in page.lines():
            lines.append([Token(tuple(r for r in w.readings() if "?" not in r), w.part, w.locus) for w in line])
        pages.append(PageText(page.name, lines))
    return pages


def unit_frequencies(pages: list[PageText]) -> Counter:
    return Counter(u for page in pages for line in page.lines for token in line if token.readings for u in token.readings[0])


def measure(pages: list[PageText], label: str, places: dict[str, int]) -> dict:
    """Neighbour pairs of a text against null (a) of the same text: counts, H, top share, z per shift, z step."""
    observed = []
    draws = [Tally() for _ in range(NULL_A_DRAWS)]
    unmatched = 0
    for page in pages:
        sims = similar_types(page)
        pairs = neighbour_pairs(page, sims)
        observed += pairs
        if not pairs:
            continue
        pool = null_a_pool(page, sims)
        if not pool:
            unmatched += len(pairs)
            continue
        rng = streams.rng(SEED, label, page.name, "null a")
        for tally in draws:
            chosen = rng.sample(pool, len(pairs)) if len(pool) >= len(pairs) else rng.choices(pool, k=len(pairs))
            for alignment in chosen:
                tally.add(alignment, places)

    seen = Tally()
    for pair in observed:
        seen.add(pair.alignment, places)
    found = compare(seen, draws, observed, unmatched)

    kappa = coherence([seen, *draws], places, row_permutations())
    found["kappa"], found["null kappa"] = float(kappa[0]), float(kappa[1:].mean())
    found["z kappa"] = float((kappa[0] - kappa[1:].mean()) / kappa[1:].std(ddof=1))
    return found


def row_permutations() -> np.ndarray:
    rng = streams.np_rng(SEED, "row permutations")
    return np.array([rng.permutation(RING) for _ in range(PERMS)])


def coherence(tallies: list[Tally], places: dict[str, int], perms: np.ndarray) -> np.ndarray:
    """
    kappa of every tally: the share of its commonest shift on the row of f57v minus the mean of that share on the
    permuted rows (the place p goes to perm[p - 1] + 1; f and p share a place and stay together).
    """
    keys = sorted({swap for tally in tallies for swap in tally.swaps if swap[0] in places and swap[1] in places})
    counts = np.array([[tally.swaps[key] for key in keys] for tally in tallies], dtype=float)
    true = top_shares(counts, keys, places, np.arange(RING))
    permuted = np.mean([top_shares(counts, keys, places, perm) for perm in perms], axis=0)
    return true - permuted


def top_shares(counts: np.ndarray, keys: list[Swap], places: dict[str, int], perm: np.ndarray) -> np.ndarray:
    """The share of the commonest shift of every row of counts (tallies x swaps) on the row with its places permuted."""
    shifts = np.array([(perm[places[y] - 1] - perm[places[x] - 1]) % RING for x, y in keys])
    binned = counts @ np.eye(RING)[shifts]
    return binned.max(axis=1) / binned.sum(axis=1)


def compare(seen: Tally, draws: list[Tally], observed: list[Pair], unmatched: int) -> dict:
    means = [statistics.fmean(d.shifts[s] for d in draws) for s in range(RING)]
    sds = [max(statistics.stdev(d.shifts[s] for d in draws), 1.0) for s in range(RING)]
    z = [(seen.shifts[s] - means[s]) / sds[s] for s in range(RING)]
    null_max = [max((d.shifts[s] - means[s]) / sds[s] for s in range(RING)) for d in draws]
    step = max(range(RING), key=lambda s: (z[s], -s))
    null_h = [d.entropy() for d in draws]
    null_top = [d.top_share() for d in draws]
    return {
        "pairs": len(observed),
        "unmatched": unmatched,
        "swaps": seen.on_row,
        "off row": seen.off_row,
        "shifts": seen.shifts,
        "null shifts": means,
        "z": z,
        "H": seen.entropy(),
        "null H": statistics.fmean(null_h),
        "z H": (statistics.fmean(null_h) - seen.entropy()) / statistics.stdev(null_h),
        "top": seen.top(),
        "top share": seen.top_share(),
        "null top share": statistics.fmean(null_top),
        "step": step,
        "z step": (z[step] - statistics.fmean(null_max)) / statistics.stdev(null_max),
        "null max z": sorted(null_max)[int(0.95 * len(null_max))],
        "consistency": seen.consistency(),
        "null consistency": statistics.fmean(d.consistency() for d in draws),
        "multi": seen.multi,
        "t->k": seen.swaps[("t", "k")],
        "null t->k": statistics.fmean(d.swaps[("t", "k")] for d in draws),
        "swap counts": seen.swaps,
        "null swaps": {key: statistics.fmean(d.swaps[key] for d in draws) for key in seen.swaps},
        "examples": examples(observed),
    }


def similar_types(page: PageText) -> dict[tuple[tuple[Units, ...], tuple[Units, ...]], Alignment]:
    """
    Every ordered pair of word types of the page that is similar, with its alignment (first -> second). The
    candidates share a variant left after at most 1 (2 from LONG_UNITS units) deletions from a reading of each:
    an edit distance of k always leaves such a common variant.
    """
    keys = sorted({token.readings for line in page.lines for token in line if token.readings})
    index = defaultdict(set)
    for k, readings in enumerate(keys):
        for r, reading in enumerate(readings):
            if len(reading) < MIN_UNITS:
                continue
            for variant in deletion_variants(reading, 2 if len(reading) >= LONG_UNITS else 1):
                index[variant].add((k, r))

    candidates = defaultdict(set)
    for bucket in index.values():
        for a, ra in bucket:
            for b, rb in bucket:
                if a < b:
                    candidates[a, b].add((ra, rb))
    out = {}
    for a, b in sorted(candidates):
        found = best_alignment(keys[a], keys[b], sorted(candidates[a, b]))
        if found is not None:
            out[keys[a], keys[b]] = found
            out[keys[b], keys[a]] = found.reversed()
    return out


def deletion_variants(units: Units, deletions: int) -> set[Units]:
    out = {units}
    frontier = {units}
    for _ in range(deletions):
        frontier = {u[:i] + u[i + 1 :] for u in frontier for i in range(len(u))}
        out |= frontier
    return out


def best_alignment(first: tuple[Units, ...], second: tuple[Units, ...], reading_pairs: list[tuple[int, int]]) -> Alignment | None:
    """The reading pair of the fewest edits (the first in canonical order on a tie); None when not similar or the same word."""
    best = None
    for ra, rb in reading_pairs:
        a, b = first[ra], second[rb]
        found = aligned(a, b)
        if found is None:
            continue
        if found[0] == 0:
            return None
        if best is None or found[0] < best.distance:
            best = Alignment(found[0], a, b, found[1])
    return best


def aligned(a: Units, b: Units) -> tuple[int, tuple[Swap, ...]] | None:
    """Distance and swaps of a and b when they are similar (at most the limit of their lengths), else None; cached."""
    key = (a, b)
    if key not in CACHE:
        shorter = min(len(a), len(b))
        CACHE[key] = None if shorter < MIN_UNITS else align_units(a, b, 2 if shorter >= LONG_UNITS else 1)
    return CACHE[key]


def align_units(a: Units, b: Units, limit: int) -> tuple[int, tuple[Swap, ...]] | None:
    """
    Levenshtein of two unit sequences and the swaps (x, y), x != y, of one optimal alignment (the diagonal first from
    the end); None when the distance is over the limit.
    """
    if abs(len(a) - len(b)) > limit:
        return None

    n, m = len(a), len(b)
    d = [[i + j if i * j == 0 else 0 for j in range(m + 1)] for i in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i - 1][j - 1] + (a[i - 1] != b[j - 1]), d[i - 1][j] + 1, d[i][j - 1] + 1)
    if d[n][m] > limit:
        return None

    swaps = []
    i, j = n, m
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                swaps.append((a[i - 1], b[j - 1]))
            i, j = i - 1, j - 1
        elif i and d[i][j] == d[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
    return d[n][m], tuple(reversed(swaps))


def neighbour_pairs(page: PageText, sims: dict) -> list[Pair]:
    """Similar pairs of next words in a line and in one part of it, neither word at the edge of the line."""
    out = []
    for line in page.lines:
        for i in range(1, len(line) - 2):
            first, second = line[i], line[i + 1]
            if first.part != second.part:
                continue
            found = sims.get((first.readings, second.readings))
            if found is not None:
                out.append(Pair(first.locus, found))
    return out


def null_a_pool(page: PageText, sims: dict) -> list[Alignment]:
    """
    Every similar ordered pair (earlier word -> later word) of the page that is not a pair of neighbours, both words
    inside their lines, the word before the second in the same part of its line and ending with the same unit
    as the first (the seam kept).
    """
    positions = defaultdict(list)
    for n, line in enumerate(page.lines):
        for i in range(1, len(line) - 1):
            if line[i].readings:
                positions[line[i].readings].append((n, i))

    pool = []
    for (ka, kb), alignment in sims.items():
        for p in positions.get(ka, ()):
            for q in positions.get(kb, ()):
                if q <= p or (q[0] == p[0] and q[1] == p[1] + 1):
                    continue
                line = page.lines[q[0]]
                before, target = line[q[1] - 1], line[q[1]]
                if before.part != target.part:
                    continue
                if before.readings and before.readings[0][-1] == ka[0][-1]:
                    pool.append(alignment)
    return pool


def pair_shifts(alignment: Alignment, places: dict[str, int]) -> list[int]:
    return [(places[y] - places[x]) % RING for x, y in alignment.swaps if x in places and y in places]


def examples(pairs: list[Pair]) -> dict[Swap, list[str]]:
    out = defaultdict(list)
    for pair in pairs:
        said = f"{display(pair.alignment.first)} {display(pair.alignment.second)} ({pair.locus})"
        for swap in pair.alignment.swaps:
            if len(out[swap]) < EXAMPLES and said not in out[swap]:
                out[swap].append(said)
    return out


def display(units: Units) -> str:
    """A reading in the wheel alphabet: one letter a unit, a unit of the a family in brackets (ot[al]y)."""
    return "".join(u if len(u) == 1 else f"[{u}]" for u in units)


def swaps_said(alignment: Alignment, places: dict[str, int]) -> str:
    out = []
    for x, y in alignment.swaps:
        shift = (places[y] - places[x]) % RING if x in places and y in places else None
        out.append(f"{display((x,))}->{display((y,))} {'off row' if shift is None else f'+{shift}'}")
    return ", ".join(out) or "indels only"


def null_b_summary(pages: list[PageText], book: dict, places: dict[str, int]) -> dict:
    """The similar neighbours of the words shuffled: seam_shuffle within the page, and the inner words of a line."""
    sims = {page.name: similar_types(page) for page in pages}
    rows = {}
    for name, shuffle in (("seam_shuffle", seam_shuffled), ("line shuffle (controller)", line_shuffled)):
        tallies, counts = [], []
        for draw in range(NULL_B_DRAWS):
            tally, n = Tally(), 0
            for page in pages:
                shuffled = shuffle(page, streams.rng(SEED, name, page.name, draw))
                for pair in neighbour_pairs(shuffled, sims[page.name]):
                    tally.add(pair.alignment, places)
                    n += 1
            tallies.append(tally)
            counts.append(n)
        sd = statistics.stdev(counts)
        rows[name] = {
            "pairs": statistics.fmean(counts),
            "sd pairs": sd,
            "z pairs": (book["pairs"] - statistics.fmean(counts)) / sd,
            "H": statistics.fmean(t.entropy() for t in tallies),
            "top share": statistics.fmean(t.top_share() for t in tallies),
            "t->k": statistics.fmean(t.swaps[("t", "k")] for t in tallies),
        }
    return {"rows": rows}


def seam_shuffled(page: PageText, rng: random.Random) -> PageText:
    """box.control.seam_shuffle on the page; a word's part stays with its place in the line."""
    flat = [token for line in page.lines for token in line]
    shaped = [[(seam_unit(t, 0), k, seam_unit(t, -1)) for t, k in zip(line, range(start, start + len(line)))] for line, start in zip(page.lines, line_starts(page))]
    shuffled = seam_shuffle([shaped], rng)[0]
    return PageText(page.name, [[placed(flat[w[1]], slot) for w, slot in zip(line, old)] for line, old in zip(shuffled, page.lines)])


def line_shuffled(page: PageText, rng: random.Random) -> PageText:
    """The inner words of every line shuffled, the first and the last in place."""
    lines = []
    for line in page.lines:
        inner = line[1:-1]
        rng.shuffle(inner)
        lines.append(line[:1] + [placed(t, slot) for t, slot in zip(inner, line[1:-1])] + line[-1:] if len(line) > 2 else list(line))
    return PageText(page.name, lines)


def seam_unit(token: Token, end: int) -> str:
    return token.readings[0][end] if token.readings else "?"


def line_starts(page: PageText) -> list[int]:
    starts, at = [], 0
    for line in page.lines:
        starts.append(at)
        at += len(line)
    return starts


def placed(token: Token, slot: Token) -> Token:
    return Token(token.readings, slot.part, token.locus)


def plant(pages: list[PageText], kind: str, rate: float, places: dict[str, int], letters: dict[int, str], frequencies: Counter) -> tuple[list[PageText], int]:
    """
    The plant: every page seam-shuffled, then in `rate` of the inner neighbour slots the second word is the first one
    again with its swaps (POS a step of +STEP on the row, NEG a unit drawn from the text), then the scribal errors.
    """
    units, weights = zip(*sorted(frequencies.items()))
    out, count = [], 0
    for page in pages:
        rng = streams.rng(SEED, "plant", kind, page.name)
        lines = [list(line) for line in seam_shuffled(page, streams.rng(SEED, "plant base", page.name)).lines]
        for line in lines:
            i = 1
            while i < len(line) - 2:
                source = line[i]
                if line[i + 1].part == source.part and source.readings and rng.random() < rate:
                    copy = (stepped if kind.startswith("POS") else drawn)(source.readings[0], rng, places, letters, units, weights)
                    if copy is not None:
                        line[i + 1] = Token((copy,), line[i + 1].part, line[i + 1].locus)
                        count += 1
                        i += 1
                i += 1
        out.append(PageText(page.name, [[erred(t, rng, units, weights) for t in line] for line in lines]))
    return out, count


def stepped(word: Units, rng: random.Random, places: dict[str, int], letters: dict[int, str], units, weights) -> Units | None:
    """One unit on the row moved by +STEP (two from LONG_UNITS units, half the time); None when no unit can move."""
    if len(word) < MIN_UNITS:
        return None
    movable = [j for j, u in enumerate(word) if u in places and (places[u] + STEP - 1) % RING + 1 in letters]
    if not movable:
        return None
    chosen = rng.sample(movable, 2 if len(word) >= LONG_UNITS and len(movable) >= 2 and rng.random() < 0.5 else 1)
    return tuple(letters[(places[u] + STEP - 1) % RING + 1] if j in chosen else u for j, u in enumerate(word))


def drawn(word: Units, rng: random.Random, places: dict[str, int], letters: dict[int, str], units, weights) -> Units | None:
    """One unit swapped for a unit drawn from the text (two from LONG_UNITS units, half the time)."""
    if len(word) < MIN_UNITS:
        return None
    chosen = rng.sample(range(len(word)), 2 if len(word) >= LONG_UNITS and rng.random() < 0.5 else 1)
    return tuple(other_unit(u, rng, units, weights) if j in chosen else u for j, u in enumerate(word))


def other_unit(unit: str, rng: random.Random, units, weights) -> str:
    while True:
        found = rng.choices(units, weights)[0]
        if found != unit:
            return found


def erred(token: Token, rng: random.Random, units, weights) -> Token:
    """A local scribal error on each unit with ERROR_RATE: half a wrong unit, half a dropped one."""
    if not token.readings:
        return token
    word, hit = [], False
    for u in token.readings[0]:
        if rng.random() >= ERROR_RATE:
            word.append(u)
            continue
        hit = True
        if rng.random() < 0.5:
            word.append(other_unit(u, rng, units, weights))
    return Token((tuple(word),), token.part, token.locus) if hit and word else token


def print_summary(found: dict) -> None:
    print(f"similar pairs {found['pairs']} (no null pool on their page: {found['unmatched']}); swaps on the row {found['swaps']}, off the row {found['off row']}")
    print(f"H {found['H']:.3f} bits against null (a) {found['null H']:.3f} (z of the deficit {found['z H']:+.2f}); "
          f"top shift {found['top']} share {found['top share']:.3f} against {found['null top share']:.3f}")
    print(f"largest excess: shift {found['step']}, z {found['z'][found['step']]:+.2f} (null's largest, 95 %: {found['null max z']:+.2f}); z step {found['z step']:+.2f} (not deciding)")
    print(f"coherence kappa {found['kappa']:+.4f} against null (a) {found['null kappa']:+.4f}: z kappa {found['z kappa']:+.2f}")
    print(f"pairs with 2+ swaps on the row {found['multi']}, all shifts equal {found['consistency']:.3f} against null (a) {found['null consistency']:.3f}")
    print(f"t->k {found['t->k']} against null (a) {found['null t->k']:.1f}")


def print_shifts(found: dict, places: dict[str, int]) -> None:
    """The shifts against null (a); a shift with |z| >= 2 with its swaps (seen against null (a))."""
    print(f"{'shift':>5} {'seen':>6} {'null a':>8} {'z':>6}")
    for s in range(RING):
        line = f"{s:>5} {found['shifts'][s]:>6} {found['null shifts'][s]:>8.1f} {found['z'][s]:>+6.2f}"
        if abs(found["z"][s]) >= 2:
            made = [(swap, n) for swap, n in found["swap counts"].most_common() if swap[0] in places and swap[1] in places and (places[swap[1]] - places[swap[0]]) % RING == s]
            line += "   " + ", ".join(f"{x}->{y} {n} vs {found['null swaps'][x, y]:.1f}" for (x, y), n in made[:5])
        print(line)


def print_swaps(found: dict, places: dict[str, int]) -> None:
    print(f"\ncommonest swaps between similar neighbours (unit -> unit, places on the row, shift; neighbours against null (a); examples):")
    for (x, y), n in found["swap counts"].most_common(SHOWN):
        where = f"{places.get(x, '-')}->{places.get(y, '-')}"
        shift = (places[y] - places[x]) % RING if x in places and y in places else "-"
        print(f"  {display((x,)):>6} -> {display((y,)):<6} {where:>7} {str(shift):>3}  {n:>4} vs {found['null swaps'][x, y]:6.1f}  " + "; ".join(found["examples"][x, y]))


@dataclass(frozen=True, slots=True)
class Token:
    """A word of a line: its readings in units of the wheel alphabet (none usable: never similar), its part, locus."""

    readings: tuple[Units, ...]
    part: int
    locus: str


@dataclass(slots=True)
class PageText:
    name: str
    lines: list[list[Token]]


@dataclass(frozen=True, slots=True)
class Alignment:
    """A similar pair: its distance, the two readings taken and the swaps first -> second."""

    distance: int
    first: Units
    second: Units
    swaps: tuple[Swap, ...]

    def reversed(self) -> Alignment:
        return Alignment(self.distance, self.second, self.first, tuple((y, x) for x, y in self.swaps))


@dataclass(frozen=True, slots=True)
class Pair:
    locus: str
    alignment: Alignment


class Tally:
    """The swaps of a set of pairs: shifts on the row, swaps off it, every swap, the pairs with 2+ swaps on the row."""

    def __init__(self) -> None:
        self.shifts = [0] * RING
        self.on_row = 0
        self.off_row = 0
        self.multi = 0
        self.equal = 0
        self.swaps: Counter = Counter()

    def add(self, alignment: Alignment, places: dict[str, int]) -> None:
        shifts = pair_shifts(alignment, places)
        for s in shifts:
            self.shifts[s] += 1
        self.on_row += len(shifts)
        self.off_row += len(alignment.swaps) - len(shifts)
        self.swaps.update(alignment.swaps)
        if len(shifts) >= 2:
            self.multi += 1
            self.equal += len(set(shifts)) == 1

    def entropy(self) -> float:
        total = sum(self.shifts)
        return -sum(c / total * math.log2(c / total) for c in self.shifts if c) if total else math.nan

    def top(self) -> int:
        return max(range(RING), key=lambda s: (self.shifts[s], -s))

    def top_share(self) -> float:
        total = sum(self.shifts)
        return self.shifts[self.top()] / total if total else math.nan

    def consistency(self) -> float:
        return self.equal / self.multi if self.multi else math.nan


if __name__ == "__main__":
    main()
