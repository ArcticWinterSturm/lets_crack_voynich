"""
Controls for the parallel passages of parallels.py (the search itself is imported, not copied).

real_texts()      the same search on real texts cut to the length of the manuscript (the middle of the file, artificial
                  pages of 150 words): passages at or above weights 20/24/28/30 against the same text shuffled inside
                  pages, the share of literally equal words among the matched ones, and the longest literal repeats.
                  A second tier does the same at 18 000 words for the short recipe books.
content_free()    the same on the output of the content-free generator gen_e (merged alphabet), against Voynich B in the
                  same alphabet and the same artificial pages.
same_sheet()      of the first 220 passages: both places on one page / sheet / section / hand, against the expectation
                  when the second place is drawn at random by page length, against the page-shuffled text, and against a
                  shuffled text with planted copies inside sheets (which also shows how many planted copies the search
                  recovers).
what_changes()    the "~" word pairs of the first 220 passages: which part differs (prefix, core, ending), where in the
                  word (start, end, middle), gallows only, number of e/i only; against "~" pairs of the shuffled search
                  and against random token pairs under the same similarity rule.
hands()           passages joining two hands and the two languages A and B, against the same two controls.

Every search is one job of a multiprocessing pool; finished jobs are pickled into $TODO_PARALLELS_CACHE when it is set.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_parallels.py
"""

from __future__ import annotations

import os
import re
import math
import pickle
import random
import parallels
from pathlib import Path
from gen_e import BEST
from gen_e import generate
from word_parts import split
from label_pages import read
from q_marker import PAGE_VAR
from lm_gain import read_text
from statistics import median
from collections import Counter
from q_marker import PAGE_HEADER
from multiprocessing import Pool
from collections import defaultdict
from lines import voynich_paragraphs

THRESHOLDS = (20, 24, 28, 30)
PAGE = 150
LINE = 10
SHORT = 18000
TEXTS = (
    "latin_platearius_practica",
    "latin_herbarium_egerton747",
    "latin_kempis_imitatio_christi",
    "greek_dioscorides_materia_medica",
    "irish_materia_medica_o_cuinn",
    "chinese_bencao_beiyao",
    "arabic_dhahabi_tibb_nabawi",
    "armenian_mkhitar_heratsi_jermants_mkhitarutiun",
    "sanskrit_vagbhata_astangahrdaya",
    "persian_ibn_ilyas_kifaya_mansuri",
    "castilian_sevillana_medicina",
    "italianmed_libro_dei_colori_sec15",
    "me_two_cookery_books",
    "frm_menagier_de_paris",
    "mdu_bartholomaeus_proprieteyten_der_dinghen_1485",
    "mhg_herbort_von_fritzlar_liet_von",
    "italian_anonimo_romano_cronica",
    "oldczech_kazani_dzikovska",
    "hebrew_bahya_hovot_halevavot",
    "hungarian_becsi_kodex",
)
SHORT_TEXTS = (
    "latin_platearius_practica",
    "castilian_macer_herbolario_1518",
    "italianmed_ricettario_galante_sec16",
    "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "enhg_krauterbuch_rezeptsammlung",
    "enhg_feldbuch_der_wundarznei",
    "oldczech_jadro_lekarske_1518",
)
GENERATOR_SEEDS = (8, 9, 10)
SHUFFLES = (71, 72)
PLANTS = ((6, 2, 30), (4, 1, 30))
GALLOWS = {"t": "k", "f": "p", "cth": "ckh", "cfh": "cph"}

Word = tuple[str, ...]


def main() -> None:
    jobs = [("voynich", None), ("voynich", "plant")] + [("voynich", seed) for seed in SHUFFLES]
    jobs += [(kind, shuffle) for kind in ("voynich150", "voynichA", "voynichB", "mergedB", "voynich_short", "voynichB_short") for shuffle in (None, 71)]
    jobs += [(f"generator:{seed}", shuffle) for seed in GENERATOR_SEEDS for shuffle in (None, 71)]
    jobs += [(f"text:{name}", shuffle) for name in TEXTS for shuffle in (None, 71)]
    jobs += [(f"short:{name}", shuffle) for name in SHORT_TEXTS for shuffle in (None, 71)]
    jobs.sort(key=lambda job: (not job[0].startswith("text:"), job[0]))
    with Pool(4) as pool:
        done = dict(pool.imap_unordered(run, jobs, chunksize=1))
    real_texts(done)
    content_free(done)
    same_sheet(done)
    what_changes(done)
    hands(done)


def run(job: tuple) -> tuple[tuple, dict]:
    cache = os.environ.get("TODO_PARALLELS_CACHE")
    path = Path(cache) / (re.sub(r"\W", "_", f"{job[0]}_{job[1]}") + ".pickle") if cache else None
    if path and path.exists():
        return job, pickle.loads(path.read_bytes())
    kind, variant = job
    tokens = source(kind)
    planted = []
    if variant == "plant":
        tokens, planted = plant(shuffled(tokens, SHUFFLES[0]), random.Random(5))
    elif variant is not None:
        tokens = shuffled(tokens, variant)
    found = parallels.search(tokens)
    parallels.similarity.cache_clear()
    out = {"tokens": tokens if kind == "voynich" else None, "found": found if kind == "voynich" else None, "planted": planted, "words": len(tokens), "types": len({t[0] for t in tokens})}
    out["counts"] = [sum(score >= t for score, *_ in found) for t in THRESHOLDS]
    matched = [(tokens[i][0], tokens[j][0]) for score, _, _, pairs in found if score >= 24 for i, j in pairs if i is not None and j is not None]
    out["literal_share"] = sum(x == y for x, y in matched) / max(len(matched), 1)
    out["repeats"] = repeats(tokens)
    if path:
        path.write_bytes(pickle.dumps(out))
    return job, out


def source(kind: str) -> list[tuple]:
    if kind == "voynich":
        return parallels.read()
    if kind == "voynich150":
        return paged([t[0] for t in parallels.read()])
    if kind in ("voynichA", "voynichB"):
        language = languages()
        return [t for t in parallels.read() if language.get(t[1]) == kind[-1]]
    if kind == "voynich_short":
        return paged([t[0] for t in parallels.read()][:SHORT])
    if kind == "voynichB_short":
        return paged([t[0] for t in source("voynichB")][:SHORT])
    if kind == "mergedB":
        return paged([w for p in voynich_paragraphs("B") for line in p for w in line])
    if kind.startswith("generator:"):
        return paged([w for p in generate(voynich_paragraphs("B"), random.Random(int(kind.split(":")[1])), *BEST) for line in p for w in line])
    length = SHORT if kind.startswith("short:") else len(parallels.read())
    words = read_text(kind.split(":")[1])
    start = max(0, (len(words) - length) // 2)
    return paged([tuple(w) for w in words[start : start + length]])


def paged(words: list[Word]) -> list[tuple]:
    return [(w, f"p{i // PAGE}", f"p{i // PAGE}.{i % PAGE // LINE + 1}", "-", "-") for i, w in enumerate(words)]


def shuffled(tokens: list[tuple], seed: int) -> list[tuple]:
    rng = random.Random(seed)
    by_page = defaultdict(list)
    for t in tokens:
        by_page[t[1]].append(t)
    mixed = []
    for page_tokens in by_page.values():
        words = [t[0] for t in page_tokens]
        rng.shuffle(words)
        mixed += [(w,) + t[1:] for w, t in zip(words, page_tokens)]
    return mixed


def plant(tokens: list[tuple], rng: random.Random) -> tuple[list[tuple], list[tuple]]:
    """
    Copies runs of words to another page of the same sheet, some of the words replaced by a similar word of the text.
    Returns the tokens and (source start, target start, length, changed) of every planted run.
    """
    sheet = {name: page.sheet for name, page in read().items()}
    span = defaultdict(list)
    for i, t in enumerate(tokens):
        span[t[1]].append(i)
    on_sheet = defaultdict(list)
    for name in span:
        on_sheet[sheet[name]].append(name)
    vocabulary = sorted({t[0] for t in tokens})
    tokens = list(tokens)
    taken = set()
    planted = []
    for length, changed, number in PLANTS:
        while sum(p[2] == length for p in planted) < number:
            a = rng.randrange(len(tokens) - length)
            page = tokens[a][1]
            others = [name for name in on_sheet[sheet[page]] if name != page and len(span[name]) > length]
            if tokens[a + length - 1][1] != page or not others:
                continue
            target = span[rng.choice(others)]
            b = target[rng.randrange(len(target) - length)]
            cells = set(range(a - 2, a + length + 2)) | set(range(b - 2, b + length + 2))
            if cells & taken or abs(a - b) < 20:
                continue
            words = [tokens[a + k][0] for k in range(length)]
            for k in rng.sample(range(length), changed):
                near = [w for w in vocabulary if 0 < parallels.similarity(words[k], w) < 1]
                if near:
                    words[k] = rng.choice(near)
            for k, w in enumerate(words):
                tokens[b + k] = (w,) + tokens[b + k][1:]
            taken |= cells
            planted.append((min(a, b), max(a, b), length, changed))
    return tokens, planted


def repeats(tokens: list[tuple]) -> dict[int, int]:
    """
    For every n: how many different runs of n words stand at two places of the text that do not overlap (inside pages).
    """
    words = [t[0] for t in tokens]
    pages = [t[1] for t in tokens]
    out = {}
    for n in range(2, 40):
        seen = defaultdict(list)
        for i in range(len(words) - n + 1):
            if pages[i] == pages[i + n - 1]:
                seen[tuple(words[i : i + n])].append(i)
        out[n] = sum(places[-1] - places[0] >= n for places in seen.values())
        if not out[n]:
            break
    return out


def longest(found: dict[int, int]) -> int:
    return max((n for n, count in found.items() if count), default=1)


def row(name: str, text: dict, control: dict) -> str:
    cells = " ".join(f"{a:>5}/{b:<4}" for a, b in zip(text["counts"], control["counts"]))
    ratio = text["counts"][0] / max(control["counts"][0], 1)
    r = text["repeats"]
    return f"  {name[:44]:<44} {text['types']:>6} {cells} {ratio:>7.1f} {text['literal_share']:>6.0%} {longest(r):>4}/{longest(control['repeats']):<2} {r.get(4, 0):>5} {r.get(5, 0):>5} {r.get(7, 0):>5}"


def real_texts(done: dict) -> None:
    head = f"  {'text':<44} {'types':>6} " + " ".join(f"{'>=' + str(t):>10}" for t in THRESHOLDS) + f" {'r20':>7} {'lit':>6} {'long':>7} {'4gr':>5} {'5gr':>5} {'7gr':>5}"
    print("1. Real texts. Passages at or above a weight: text/shuffled inside pages; r20 = ratio at weight 20; lit = share of literally equal words among matched words of passages >= 24; long = longest run of words standing twice, text/shuffled; 4gr, 5gr, 7gr = different runs of 4, 5, 7 words standing twice")
    print(head)
    print(row("Voynich, real pages", done["voynich", None], done["voynich", SHUFFLES[0]]))
    print(row("Voynich, real pages, second shuffle", done["voynich", None], done["voynich", SHUFFLES[1]]))
    for kind in ("voynich150", "voynichA", "voynichB"):
        print(row(kind, done[kind, None], done[kind, 71]))
    ratios = defaultdict(list)
    for name in TEXTS:
        text, control = done[f"text:{name}", None], done[f"text:{name}", 71]
        print(row(name, text, control))
        for k, t in enumerate(THRESHOLDS):
            ratios[t].append(text["counts"][k] / max(control["counts"][k], 1))
        ratios["long"].append(longest(text["repeats"]))
        ratios["count"].append(text["counts"][0])
        ratios["lit"].append(text["literal_share"])
    voynich, control = done["voynich150", None], done["voynich150", 71]
    print("  real texts, ratio text/shuffled: " + "; ".join(f">={t}: median {median(ratios[t]):.1f}, least {min(ratios[t]):.1f}, Voynich (150-word pages) {voynich['counts'][k] / max(control['counts'][k], 1):.1f}" for k, t in enumerate(THRESHOLDS)))
    print(f"  passages >= 20 in real texts: least {min(ratios['count'])}, median {median(ratios['count'])}; Voynich {voynich['counts'][0]}. Longest literal run: least {min(ratios['long'])}, median {median(ratios['long'])}; Voynich {longest(voynich['repeats'])}. Literal share: least {min(ratios['lit']):.0%}, median {median(ratios['lit']):.0%}; Voynich {voynich['literal_share']:.0%}")
    print(f"  second tier, {SHORT} words:")
    print(head)
    for kind in ("voynich_short", "voynichB_short"):
        print(row(kind, done[kind, None], done[kind, 71]))
    for name in SHORT_TEXTS:
        print(row(name, done[f"short:{name}", None], done[f"short:{name}", 71]))


def content_free(done: dict) -> None:
    print("\n2. Content-free generator gen_e against Voynich B, both in the merged alphabet and in 150-word pages (columns as above)")
    print(row("Voynich B, merged alphabet", done["mergedB", None], done["mergedB", 71]))
    for seed in GENERATOR_SEEDS:
        print(row(f"generator, seed {seed}", done[f"generator:{seed}", None], done[f"generator:{seed}", 71]))
    for k, t in enumerate(THRESHOLDS):
        made = [done[f"generator:{seed}", None]["counts"][k] for seed in GENERATOR_SEEDS]
        mixed = [done[f"generator:{seed}", 71]["counts"][k] for seed in GENERATOR_SEEDS]
        print(f"  weight >= {t}: manuscript {done['mergedB', None]['counts'][k]} (shuffled {done['mergedB', 71]['counts'][k]}); generator {made} (shuffled {mixed})")


def languages() -> dict[str, str]:
    out = {}
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            out[header.group(1)] = dict(PAGE_VAR.findall(header.group(2))).get("L", "?")
    return out


def attributes() -> dict[str, dict[str, str]]:
    language = languages()
    return {name: {"page": name, "sheet": page.sheet, "section": page.section, "hand": page.hand, "language": language.get(name, "?")} for name, page in read().items()}


def expected(pairs: list[tuple[str, str]], weights: Counter, attribute: dict[str, str], known: set[str] | None = None) -> tuple[int, int, float, float]:
    """
    Pairs with the same value of the attribute, the number of pairs counted, and the mean and deviation of that number
    when the second page is drawn by page length (among pages with a known value).
    """
    pool = {page: w for page, w in weights.items() if known is None or attribute[page] in known}
    total = sum(pool.values())
    by_value = Counter()
    for page, w in pool.items():
        by_value[attribute[page]] += w
    used = [(a, b) for a, b in pairs if a in pool and b in pool]
    same = sum(attribute[a] == attribute[b] for a, b in used)
    chances = [by_value[attribute[a]] / total for a, _ in used]
    return same, len(used), sum(chances), math.sqrt(sum(p * (1 - p) for p in chances))


def page_pairs(result: dict, top: int | None = parallels.KEEP, weight: float = 0.0) -> list[tuple[str, str]]:
    tokens = result["tokens"]
    return [(tokens[a][1], tokens[b][1]) for score, a, b, _ in result["found"][:top] if score >= weight]


def same_sheet(done: dict) -> None:
    info = attributes()
    weights = Counter(t[1] for t in done["voynich", None]["tokens"])
    print(f"\n3. Where the two places lie (first {parallels.KEEP} passages): same value / pairs, expected by a random second place (mean ± deviation), z")
    sets = [("manuscript", page_pairs(done["voynich", None])), ("manuscript, weight >= 24", page_pairs(done["voynich", None], None, 24))]
    sets += [(f"shuffled inside pages, seed {seed}", page_pairs(done["voynich", seed])) for seed in SHUFFLES]
    sets += [("shuffled, weight >= 24 (both seeds)", [p for seed in SHUFFLES for p in page_pairs(done["voynich", seed], None, 24)])]
    sets += [("shuffled + planted copies in sheets", page_pairs(done["voynich", "plant"]))]
    for label, pairs in sets:
        print(f"  {label}")
        for name in ("page", "sheet", "section", "hand"):
            attribute = {page: values[name] for page, values in info.items()}
            same, used, mean, deviation = expected(pairs, weights, attribute, {"1", "2", "3", "4", "5"} if name == "hand" else None)
            print(f"    same {name:<8} {same:>4}/{used:<4} expected {mean:6.1f} ± {deviation:4.1f}  z {(same - mean) / max(deviation, 1e-9):+6.1f}")
        other = sum(a != b and info[a]["sheet"] == info[b]["sheet"] for a, b in pairs)
        print(f"    same sheet, different page: {other}")
    result = done["voynich", "plant"]
    for length, changed, number in PLANTS:
        hits = Counter()
        for a, b, n, _ in result["planted"]:
            if n != length:
                continue
            best = max((score for score, _, _, pairs in result["found"] if any(i is not None and j is not None and a <= i < a + n and b <= j < b + n for i, j in pairs)), default=0)
            for t in (0.1,) + THRESHOLDS:
                hits[t] += best >= t
        print(f"  planted runs of {length} words with {changed} changed ({number} of them): found at all {hits[0.1]}, at weight " + ", ".join(f">={t}: {hits[t]}" for t in THRESHOLDS))
    base, planted = done["voynich", SHUFFLES[0]], done["voynich", "plant"]
    print(f"  passages at weights {THRESHOLDS}: shuffled {base['counts']}, shuffled + planted {planted['counts']}")


def changed_pairs(result: dict, top: int | None = parallels.KEEP) -> list[tuple[Word, Word]]:
    tokens = result["tokens"]
    return [(tokens[i][0], tokens[j][0]) for _, _, _, pairs in result["found"][:top] for i, j in pairs if i is not None and j is not None and tokens[i][0] != tokens[j][0]]


def squeeze(word: Word) -> str:
    return re.sub(r"i+", "i", re.sub(r"e+", "e", "".join(word)))


def describe(x: Word, y: Word) -> list[str]:
    out = []
    differing = [name for name, a, b in zip(("prefix", "core", "ending"), split(x), split(y)) if a != b]
    out.append("part: " + (differing[0] + " only" if len(differing) == 1 else "more parts"))
    front = next((k for k, (a, b) in enumerate(zip(x, y)) if a != b), min(len(x), len(y)))
    back = next((k for k, (a, b) in enumerate(zip(reversed(x[front:]), reversed(y[front:]))) if a != b), min(len(x), len(y)) - front)
    out.append("place: " + ("start" if not front and back else "end" if front and not back else "middle" if front else "start and end"))
    if tuple(GALLOWS.get(g, g) for g in x) == tuple(GALLOWS.get(g, g) for g in y):
        out.append("kind: gallows only")
    elif squeeze(x) == squeeze(y):
        out.append("kind: number of e/i only")
    else:
        out.append("kind: other")
    return out


def what_changes(done: dict) -> None:
    real = changed_pairs(done["voynich", None])
    control = [p for seed in SHUFFLES for p in changed_pairs(done["voynich", seed])]
    rng = random.Random(3)
    words = [t[0] for t in done["voynich", None]["tokens"]]
    chance = []
    while len(chance) < 4000:
        x, y = rng.choice(words), rng.choice(words)
        if 0 < parallels.similarity(x, y) < 1:
            chance.append((x, y))
    print(f"\n4. What differs in the '~' pairs: first {parallels.KEEP} passages of the manuscript ({len(real)} pairs), of the page-shuffled text ({len(control)} pairs, two shuffles), random similar token pairs ({len(chance)}); ± is the binomial deviation of the manuscript share")
    tallies = [Counter(label for x, y in pairs for label in describe(x, y)) for pairs in (real, control, chance)]
    for label in sorted(set().union(*tallies)):
        shares = [tally[label] / n for tally, n in zip(tallies, (len(real), len(control), len(chance)))]
        deviation = math.sqrt(shares[0] * (1 - shares[0]) / len(real))
        print(f"  {label:<28} manuscript {shares[0]:6.1%} ± {deviation:4.1%}   shuffled {shares[1]:6.1%}   random similar {shares[2]:6.1%}")
    lengths = [sum(len(x) + len(y) for x, y in pairs) / 2 / len(pairs) for pairs in (real, control, chance)]
    print("  mean word length of the pairs (glyphs): " + ", ".join(f"{v:.2f}" for v in lengths))


def hands(done: dict) -> None:
    info = attributes()
    weights = Counter(t[1] for t in done["voynich", None]["tokens"])
    print(f"\n5. Passages joining two hands / two languages (first {parallels.KEEP}): different / pairs, expected by a random second place, z")
    sets = [("manuscript", page_pairs(done["voynich", None])), ("manuscript, weight >= 24", page_pairs(done["voynich", None], None, 24))]
    sets += [(f"shuffled inside pages, seed {seed}", page_pairs(done["voynich", seed])) for seed in SHUFFLES]
    for label, pairs in sets:
        print(f"  {label}")
        for name, known in (("hand", {"1", "2", "3", "4", "5"}), ("language", {"A", "B"})):
            attribute = {page: values[name] for page, values in info.items()}
            same, used, mean, deviation = expected(pairs, weights, attribute, known)
            print(f"    different {name:<8} {used - same:>4}/{used:<4} expected {used - mean:6.1f} ± {deviation:4.1f}  z {(mean - same) / max(deviation, 1e-9):+6.1f}")
            if label == "manuscript":
                print("      " + ", ".join(f"{x}–{y} {n}" for (x, y), n in Counter(tuple(sorted((attribute[a], attribute[b]))) for a, b in pairs).most_common(8)))


if __name__ == "__main__":
    main()
