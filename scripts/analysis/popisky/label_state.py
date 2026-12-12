"""
Do the labels need a cipher with state? (RemoteFox, 22 Oct 2026: in the labels the same word stands at different
things and different words at the same thing, so the same cipher word must mean different things on different
pages, and then equality of words, even of a wheel word against the text, means nothing.)

Data: every word of three glyphs or more on a label locus (box.sources under the battery's transcription and
alphabet: kind L, the readable words; his reading where he read the page, ZL elsewhere), its page, section (the
page's picture) and the kind of thing from the locus type (Word.locus_type: Lz Ln figure, Lt water, Ls star, Lf Lp
plant, Lc vessel; L0 La Lx other). Words are compared in the units of the alphabet profile: two occurrences are one
word when every unit has the same set of readings; r and s apart, and again with rs_hook (the transcription mixes
them up). Until 30 Oct 2026 the labels came from box.sources.labels.read (ZL read by itself) and canon_alphabet with
sh as s, r or d; under ZL the words, pages, loci, kinds and sections are the same (tests/test_label_state.py). The only identity of a drawn object the transcription gives is the zodiac
sign: Aries and Taurus each stand on two pages (f70v1 f71r, f71v f72r1). There is no link label -> individual
object in the repo beyond that (by eye, docs/pozorovani/popisky_opakovane.md: only `dar` on f99r and f99v).

Measures on a set of labels (the same code on the manuscript and on every simulated set):
    types           distinct label words
    within_share    share of pairs of equal words that stand on one page (W / (W + X))
    cross_section   share of cross-page pairs of equal words whose pages are of different sections
    kind_same       share of cross-page pairs of equal words (both at a concrete kind) at the same kind
    multi_kind      words that stand at two concrete kinds or more
    sign_excess     words shared by the two pages of one sign minus the mean shared by two pages of different
                    signs (zodiac only)

Machines (simulation): label places exactly as in the manuscript; plain labels from a period text of
data/period (words of 4 letters or more, the first 60 000): the text is cut into one region per kind of thing,
every page and kind draws its labels from a window of WINDOW words inside its region (the two pages of one sign
share the window: one object, one set of names), and a share GENERIC of labels comes from the whole text. A
cipher word is drawn for every key from the manuscript's text words (not labels), weighted by count ** FLATTENING
(1 = as the text uses them, 0 = every text word alike; labels repeat less than words drawn from the text would,
so the flattening is fitted too). The key is
    stateless   the plain word
    page        the plain word and the page (state = page)
    section     the plain word and the section
    occurrence  the plain word and the place (state = line or previous word; for one-word labels on their own
                line the same as a homophone chosen freely per occurrence)
Every cipher word has a scribal error (one unit replaced) with probability ERROR. WINDOW, GENERIC and FLATTENING
are fitted per machine and text to the manuscript on all measures (the setting nearest to it, scale = the spread
of the shuffle, TYPES_SCALE for types): every machine gets its best chance; then REPEATS fresh sets are measured.

Null for the manuscript alone: the words shuffled among all label places, SHUFFLES times (keeps the words and
the places, breaks page and kind; its spread is the scale of the fit). Control: for every text, one planted set from every machine at its fitted
setting is classified against the sets of all other texts (sum of squared z over the measures); the planted
machine must come out first. Nothing is merged but what the canon reads as one.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/popisky/label_state.py [--transcription zl] [--alphabet rs_hook] > label_state_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import re
import sys
import math
import random
import bisect
import argparse
import statistics
import multiprocessing
from lines import GLYPHS
from box import result
from box import sources
from pathlib import Path
from box.control import streams
from itertools import combinations
from dataclasses import dataclass
from collections import Counter
from collections import defaultdict
from box.sources.labels import MINIMUM

COST = "heavy"
KINDS = {"Lz": "figure", "Ln": "figure", "Lt": "water", "Ls": "star", "Lf": "plant", "Lp": "plant", "Lc": "vessel"}
CONCRETE = ("figure", "water", "star", "plant", "vessel")
SIGNS = {
    "f70v2": "Pisces",
    "f70v1": "Aries",
    "f71r": "Aries",
    "f71v": "Taurus",
    "f72r1": "Taurus",
    "f72r2": "Gemini",
    "f72r3": "Cancer",
    "f72v3": "Leo",
    "f72v2": "Virgo",
    "f72v1": "Libra",
    "f73r": "Scorpius",
    "f73v": "Sagittarius",
}
MACHINES = ("stateless", "page", "section", "occurrence")
MEASURES = ("types", "within_share", "cross_section", "kind_same", "multi_kind", "sign_excess")
WINDOWS = (10, 25, 60, 150, 400, 1000, 2500)
GENERICS = (0.0, 0.25)
FLATTENINGS = (1.0, 0.75, 0.5, 0.25, 0.0)
ERROR = 0.04
SHUFFLES = 1000
REPEATS = 10
TYPES_SCALE = 15.0
PLAIN_WORDS = 60000
SMALLEST_TEXT = 9000
PERIOD = Path("period")
PLAIN_WORD = re.compile(r"[^\W\d_]{4,}")

Key = tuple[frozenset, ...]


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the manuscript's distance to every machine, the control's right shares."""
    found = analyse(setting)
    distances, right, observed = found["distances"], found["right"], found["observed"]
    nearest = min(distances, key=distances.get)
    numbers = [result.Number(f"distance {m}", distances[m], "", f"vzdálenost rukopisu od stroje {CZECH[m]}") for m in MACHINES]
    numbers += [result.Number(name, observed[name], "", f"popisky: {name}") for name in MEASURES]
    numbers += [result.Number(f"right {m}", right[m], "", f"kontrola: zasazený stroj {CZECH[m]} poznán") for m in MACHINES]
    passed = all(right[m] > max(found["confusion"][m][other] / found["texts"] for other in MACHINES if other != m) for m in MACHINES)
    return result.Result(
        name="label_state",
        title="Popisky a šifra se stavem",
        question="Potřebují popisky šifru se stavem (stejné slovo u různých věcí, různá slova u téže)?",
        sentence=f"Rukopis je nejblíž stroji {CZECH[nearest]}: vzdálenost " + ", ".join(f"{CZECH[m]} {result.czech(distances[m])}" for m in MACHINES) + f" ({found['texts']} dobových textů); kontrola poznala zasazené stroje " + " / ".join(result.czech(right[m]) for m in MACHINES) + ".",
        numbers=tuple(numbers),
        null="slova přeházená mezi místy popisků (1000 losů; měřítko přizpůsobení)",
        check=result.Check(passed, "zasazená sada každého stroje se musí zařadit ke svému stroji častěji než k jinému" + (": prošla." if passed else ": neprošla."), bounds=tuple(result.bound(f"{m} right over other", right[m] - max(found["confusion"][m][other] / found["texts"] for other in MACHINES if other != m), "> 0", label=f"zasazený stroj {CZECH[m]}: podíl poznání minus nejčastější záměna", sigma=math.hypot(result.share_sigma(right[m], found["texts"]), result.share_sigma(max(found["confusion"][m][other] / found["texts"] for other in MACHINES if other != m), found["texts"]))) for m in MACHINES)),
        verdict=(result.NO if nearest == "stateless" else result.HOLDS) if passed else result.CHECK_FAILED,
        facts=("I161",),
        reads="slova popisků o třech glyfech a víc (box.sources, druh L), druh věci z typu lokusu, oddíl z obrázku stránky",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    return parser.parse_args()


def analyse(setting: sources.Sources) -> dict:
    """The whole run as the printout shows it; returns the manuscript's measures and distances and the control."""
    label_text = setting.pages(kind="L", layers=("unreadable",))
    banner = sources.banner(label_text)
    print(banner)
    labels = read_labels(label_text, setting.alphabet)
    labels_rs = read_labels(label_text, setting.hooked().alphabet)
    print_prediction()
    SHUFFLE_SCALE.clear()
    describe_manuscript(labels, labels_rs)

    global TEXT_WORDS, TEXT_CUMULATIVE, PLACES, UNITS, OBSERVED, FIT_SCALE
    TEXT_WORDS, TEXT_CUMULATIVE, UNITS = text_distribution(setting.pages(kind="PCR", layers=("unreadable",)), setting.alphabet)
    PLACES = [(label.page, label.section, label.kind) for label in labels]
    observed = measure(labels)
    OBSERVED = observed
    FIT_SCALE = {"types": TYPES_SCALE, **SHUFFLE_SCALE}

    texts = sorted(PERIOD.glob("*.txt"))
    with multiprocessing.get_context("fork").Pool(1) as pool:
        results = [found for found in pool.imap(simulate_text, texts, chunksize=4) if found is not None]

    print(f"\n## Simulation: {len(results)} period texts of {len(texts)} (the rest under {SMALLEST_TEXT} words)")
    print_fits(results)
    print_distributions(results, observed)
    confusion = print_control(results)
    distances = print_manuscript_class(results, observed)
    right = {m: confusion[m][m] / len(results) for m in MACHINES}
    return {"observed": observed, "distances": distances, "confusion": confusion, "right": right, "texts": len(results), "banner": banner}


def print_prediction() -> None:
    print("# Labels and a cipher with state")
    print()
    print("Prediction, written before the numbers:")
    print("- control: stateless and page planted sets come out as themselves; section is close to stateless (labels")
    print("  rarely repeat across sections anyway) and may be confused with it; occurrence is the easiest to tell")
    print("  (no page clustering, no sign sharing).")
    print("- manuscript: page clustering above the shuffle (I29: 35 against 17,6) speaks against occurrence; equal")
    print("  words at different kinds speak for collisions or generic words, which every machine has; I expect the")
    print("  manuscript to sit between stateless and page and the measures not to decide between them.")


@dataclass(frozen=True)
class Label:
    page: str
    section: str
    kind: str
    key: Key
    shown: str


def read_labels(text: sources.Text, alphabet: sources.Alphabet) -> list[Label]:
    labels = []
    for page in text:
        for word in page.words():
            if len(GLYPHS.findall(word.written)) < MINIMUM:
                continue

            key, shown = wheel_key(word.written, alphabet)
            labels.append(Label(page.name, page.picture, KINDS.get(word.locus_type, "other"), key, shown))
    return labels


def wheel_key(written: str, alphabet: sources.Alphabet) -> tuple[Key, str]:
    readings = alphabet.units(written)
    key = tuple(frozenset(unit) for unit in readings)
    shown = "".join("".join(unit[0]) for unit in readings)
    return key, shown


def describe_manuscript(labels: list[Label], labels_rs: list[Label]) -> None:
    print("\n## Manuscript labels (units alphabet of the canon)")
    for name, chosen in (("r and s apart", labels), ("rs_hook", labels_rs)):
        values = measure(chosen)
        print(f"\n{name}: tokens {len(chosen)}, " + ", ".join(f"{m} {format_value(values[m])}" for m in MEASURES))
        pairs = pair_counts(chosen)
        print(f"  pairs of equal words: within page {pairs[0]}, across pages {pairs[1]}")
        compare_with_shuffle(chosen, values)

    print_examples(labels)
    print_signs(labels)


def compare_with_shuffle(labels: list[Label], observed: dict) -> None:
    rng = random.Random(streams.salted_seed(1))
    keys = [label.key for label in labels]
    rows = []
    for _ in range(SHUFFLES):
        rng.shuffle(keys)
        rows.append(measure([Label(l.page, l.section, l.kind, k, "") for l, k in zip(labels, keys)]))

    for name in MEASURES[1:]:
        column = [row[name] for row in rows]
        mean = statistics.mean(column)
        deviation = statistics.pstdev(column) or 1e-9
        if labels[0].shown and not SHUFFLE_SCALE.get(name):
            SHUFFLE_SCALE[name] = deviation
        print(
            f"  {name:14s} manuscript {format_value(observed[name])}  shuffled {format_value(mean)} +- {format_value(deviation)}  z {(observed[name] - mean) / deviation:+.1f}"
        )


def print_examples(labels: list[Label]) -> None:
    uses = defaultdict(list)
    for label in labels:
        uses[label.key].append(label)

    repeated = sorted((found for found in uses.values() if len(found) >= 2), key=len, reverse=True)
    kinds_per_word = Counter(len({l.kind for l in found if l.kind in CONCRETE}) for found in repeated)
    print(
        f"\nrepeated words {len(repeated)}; by number of concrete kinds they stand at: {dict(sorted(kinds_per_word.items()))}"
    )
    print("most repeated (wheel alphabet: page kind):")
    for found in repeated[:12]:
        places = ", ".join(f"{l.page} {l.kind}" for l in found)
        print(f"  {found[0].shown:10s} {len(found):2d}x  {places}")


def print_signs(labels: list[Label]) -> None:
    words = defaultdict(set)
    for label in labels:
        if label.page in SIGNS:
            words[label.page].add(label.key)

    print("\none sign on two pages (the only identity of a drawn object in the transcription):")
    for a, b in combinations(sorted(words), 2):
        if SIGNS[a] == SIGNS[b]:
            shared = words[a] & words[b]
            shown = [l.shown for l in labels if l.page == a and l.key in shared]
            print(
                f"  {SIGNS[a]}: {a} {len(words[a])} words, {b} {len(words[b])} words, shared {len(shared)}: {' '.join(sorted(set(shown)))}"
            )
    others = [len(words[a] & words[b]) for a, b in combinations(sorted(words), 2) if SIGNS[a] != SIGNS[b]]
    print(
        f"  pages of different signs: shared {statistics.mean(others):.2f} on average, max {max(others)}, over {len(others)} pairs"
    )


def measure(labels: list[Label]) -> dict:
    pair_within, pair_across = pair_counts(labels)
    by_key = defaultdict(list)
    for label in labels:
        by_key[label.key].append(label)

    same_section = 0
    kind_pairs = 0
    kind_same = 0
    multi_kind = 0
    for found in by_key.values():
        if len(found) < 2:
            continue

        pages = Counter(l.page for l in found)
        sections = Counter(l.section for l in found)
        same_section += pairs(sections.values()) - pairs(pages.values())
        concrete = [l for l in found if l.kind in CONCRETE]
        kinds = Counter(l.kind for l in concrete)
        page_kinds = Counter((l.page, l.kind) for l in concrete)
        kind_pairs += pairs([len(concrete)]) - pairs(Counter(l.page for l in concrete).values())
        kind_same += pairs(kinds.values()) - pairs(page_kinds.values())
        multi_kind += len(kinds) >= 2

    return {
        "types": len(by_key),
        "within_share": pair_within / max(1, pair_within + pair_across),
        "cross_section": (pair_across - same_section) / max(1, pair_across),
        "kind_same": kind_same / max(1, kind_pairs),
        "multi_kind": multi_kind,
        "sign_excess": sign_excess(labels),
    }


def pair_counts(labels: list[Label]) -> tuple[int, int]:
    words = Counter(label.key for label in labels)
    on_page = Counter((label.page, label.key) for label in labels)
    within = pairs(on_page.values())
    return within, pairs(words.values()) - within


def pairs(counts) -> int:
    return sum(n * (n - 1) // 2 for n in counts)


def sign_excess(labels: list[Label]) -> float:
    words = defaultdict(set)
    for label in labels:
        if label.page in SIGNS:
            words[label.page].add(label.key)

    same = []
    other = []
    for a, b in combinations(sorted(words), 2):
        (same if SIGNS[a] == SIGNS[b] else other).append(len(words[a] & words[b]))
    return statistics.mean(same) - statistics.mean(other)


def text_distribution(text: sources.Text, alphabet: sources.Alphabet) -> tuple[list[Key], dict[float, list[float]], list[frozenset]]:
    counts = Counter()
    for word in text.words():
        if len(GLYPHS.findall(word.written)) >= MINIMUM:
            counts[wheel_key(word.written, alphabet)[0]] += 1

    words = list(counts)
    cumulative = {}
    for flattening in FLATTENINGS:
        total = 0.0
        cumulative[flattening] = []
        for word in words:
            total += counts[word] ** flattening
            cumulative[flattening].append(total)
    units = sorted({unit for word in words for unit in word}, key=sorted)
    return words, cumulative, units


def simulate_text(path: Path) -> dict | None:
    plain = PLAIN_WORD.findall(path.read_text(encoding="utf-8", errors="replace")[: PLAIN_WORDS * 12].lower())[
        :PLAIN_WORDS
    ]
    if len(plain) < SMALLEST_TEXT:
        return None

    seed = sum(path.name.encode())
    simulated = {"text": path.stem, "fits": {}, "sets": {}, "planted": {}}
    for machine in MACHINES:
        best = None
        for window in WINDOWS:
            for generic in GENERICS:
                for flattening in FLATTENINGS:
                    setting = (window, generic, flattening)
                    distance = fit_distance(measure(simulate(plain, machine, setting, random.Random(streams.salted_seed(seed + 1)))))
                    if best is None or distance < best[0]:
                        best = (distance, setting)

        setting = best[1]
        simulated["fits"][machine] = setting
        simulated["sets"][machine] = [
            measure(simulate(plain, machine, setting, random.Random(streams.salted_seed(seed * 7 + r)))) for r in range(REPEATS)
        ]
        simulated["planted"][machine] = measure(simulate(plain, machine, setting, random.Random(streams.salted_seed(seed * 13 + 999))))
    return simulated


def fit_distance(values: dict) -> float:
    return sum(((values[name] - OBSERVED[name]) / FIT_SCALE[name]) ** 2 for name in MEASURES)


def simulate(plain: list[str], machine: str, setting: tuple[int, float, float], rng: random.Random) -> list[Label]:
    window, generic, flattening = setting
    regions = {kind: i for i, kind in enumerate((*CONCRETE, "other"))}
    size = len(plain) // len(regions)
    window = min(window, size)
    windows = {}
    cipher = {}
    labels = []
    for index, (page, section, kind) in enumerate(PLACES):
        owner = (SIGNS.get(page, page), kind)
        if owner not in windows:
            windows[owner] = regions[kind] * size + rng.randrange(max(1, size - window))
        if rng.random() < generic:
            word = plain[rng.randrange(len(plain))]
        else:
            word = plain[windows[owner] + rng.randrange(window)]

        state = {"stateless": (), "page": (page,), "section": (section,), "occurrence": (index,)}[machine]
        key = (word, *state)
        if key not in cipher:
            cipher[key] = draw_text_word(flattening, rng)
        written = cipher[key]
        if rng.random() < ERROR:
            written = with_scribal_error(written, rng)
        labels.append(Label(page, section, kind, written, ""))
    return labels


def draw_text_word(flattening: float, rng: random.Random) -> Key:
    cumulative = TEXT_CUMULATIVE[flattening]
    return TEXT_WORDS[bisect.bisect_right(cumulative, rng.random() * cumulative[-1])]


def with_scribal_error(word: Key, rng: random.Random) -> Key:
    position = rng.randrange(len(word))
    return (*word[:position], rng.choice(UNITS), *word[position + 1 :])


def print_fits(results: list[dict]) -> None:
    print("\nfitted settings (window, generic share, flattening of the cipher word distribution) over texts:")
    for machine in MACHINES:
        found = Counter(simulated["fits"][machine] for simulated in results)
        print(f"  {machine:10s} " + ", ".join(f"{w}/{g}/{a} x{n}" for (w, g, a), n in found.most_common(5)))


def print_distributions(results: list[dict], observed: dict) -> None:
    print("\nmeasures, machines (mean +- sd over texts and repeats) against the manuscript (r and s apart):")
    print(f"  {'measure':14s} {'manuscript':>10s}  " + "  ".join(f"{m:>22s}" for m in MACHINES))
    for name in MEASURES:
        cells = []
        for machine in MACHINES:
            column = [row[name] for simulated in results for row in simulated["sets"][machine]]
            mean = statistics.mean(column)
            deviation = statistics.pstdev(column) or 1e-9
            cells.append(
                f"{format_value(mean)} +- {format_value(deviation)} z{(observed[name] - mean) / deviation:+5.1f}"
            )
        print(f"  {name:14s} {format_value(observed[name]):>10s}  " + "  ".join(f"{c:>22s}" for c in cells))


def print_control(results: list[dict]) -> dict[str, Counter]:
    print(
        "\ncontrol: planted set of every text classified against the sets of all other texts (rows planted, columns chosen):"
    )
    totals = moment_sums(results)
    confusion = {m: Counter() for m in MACHINES}
    for simulated in results:
        others = subtract(totals, moment_sums([simulated]))
        for machine in MACHINES:
            confusion[machine][classify(simulated["planted"][machine], others)[0]] += 1

    print(f"  {'planted':10s} " + " ".join(f"{m:>10s}" for m in MACHINES))
    for machine in MACHINES:
        row = confusion[machine]
        print(
            f"  {machine:10s} "
            + " ".join(f"{row[m]:>10d}" for m in MACHINES)
            + f"   right {row[machine] / sum(row.values()):.2f}"
        )
    return confusion


def print_manuscript_class(results: list[dict], observed: dict) -> dict[str, float]:
    chosen, distances = classify(observed, moment_sums(results))
    print("\nmanuscript, distance to every machine (sum of squared z over the measures; lower is nearer):")
    for machine in MACHINES:
        print(f"  {machine:10s} {distances[machine]:10.1f}")
    print(f"  nearest: {chosen}")
    return distances


def moment_sums(results: list[dict]) -> dict:
    sums = {}
    for machine in MACHINES:
        for name in MEASURES:
            column = [row[name] for simulated in results for row in simulated["sets"][machine]]
            sums[machine, name] = (len(column), sum(column), sum(v * v for v in column))
    return sums


def subtract(totals: dict, part: dict) -> dict:
    return {key: tuple(a - b for a, b in zip(totals[key], part[key])) for key in totals}


def classify(values: dict, sums: dict) -> tuple[str, dict]:
    distances = {}
    for machine in MACHINES:
        total = 0.0
        for name in MEASURES:
            count, first, second = sums[machine, name]
            mean = first / count
            deviation = math.sqrt(max(second / count - mean * mean, 1e-12))
            total += ((values[name] - mean) / deviation) ** 2
        distances[machine] = total
    return min(distances, key=distances.get), distances


def format_value(value: float) -> str:
    if isinstance(value, int) or math.isclose(value, round(value)) and abs(value) >= 10:
        return f"{value:.0f}"
    return f"{value:.3f}"


TEXT_WORDS: list[Key] = []
TEXT_CUMULATIVE: dict[float, list[float]] = {}
UNITS: list[frozenset] = []
PLACES: list[tuple[str, str, str]] = []
OBSERVED: dict = {}
FIT_SCALE: dict = {}
SHUFFLE_SCALE: dict = {}


CZECH = {"stateless": "bez stavu", "page": "se stavem po stránce", "section": "se stavem po oddílu", "occurrence": "s volbou po výskytu"}


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
