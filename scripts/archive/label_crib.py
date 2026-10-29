"""
Brute force over names: do the labels of the zodiac and astronomical pages spell known names? (idea by RemoteFox, 2 Oct 2026)

A label and a name (sign, month, planet, star, lunar mansion; one list per language in names/*.tsv) fit when
they have the same number of units and the same pattern of repeats. Every fitting pair gives a piece of a key
(glyph -> letter). Pieces that do not contradict each other are collected into one key (greedy growth from many
seed pairs, a label and a name used once); the score of a key is the summed length of the labels it turns into
names of one language. Three modes: all letters, consonants only (the Semitic skeleton or the name without
vowels), and a letter allowed two glyphs. Two forms of the labels: as transcribed, and with the free variants
merged (t->k, f->p, sh->ch, cth->ckh, cfh->cph, runs of i).

Parts of the output:
- planted signal: a real name list written with a random key and mixed 1:4 with Voynich labels, against the same
  number of Voynich labels alone;
- real labels against three nulls that cannot be names: words of the running text of the same lengths, such
  words that also begin with the same two glyphs as the label (labels begin with ot- and ok- far more often than
  text words do, and that alone fits names with one prefix, like the Arabic article), and the labels with the
  glyphs shuffled inside the label (NULLS draws each);
- zodiac by sign: on the page of sign S a label (or a word of the ring text) that is the name of S or of its
  month, one key for all pages; against the sign names dealt to the wrong pages;
- the proposal from the literature, doaro / doary on f68r3 = Taurus, and what its key does to f68r1-3;
- the single fits with the most repeats, and how many as good the nulls give.
Results go to label_crib.tsv, samples for blind reading to crib_read/ with the key in crib_read_key.txt.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/label_crib.py
"""

from __future__ import annotations

import re
import sys
import random
import statistics
import unicodedata
import numpy as np
import label_pages
from pathlib import Path
from collections import Counter
from multiprocessing import Pool
from variants import FREE_VARIANTS

MINIMUM = 4
SEEDS = 600
LOOK = 24
KEEP = 6
NULLS = 40
DEALS = 200
SPARSE = 10
SHARE = 5
MODES = ("letters", "consonants", "two glyphs")
FORMS = ("raw", "merged")
MERGE = {**FREE_VARIANTS, "sh": "ch"}
VOWELS = set("aeiouyαεηιουω")
FOLD = str.maketrans("ךםןףץٱةىς", "כמנפצاهيσ")
ASTRO = re.compile(r"f6[789]|f70r")
SIGNS = "aries taurus gemini cancer leo virgo libra scorpio sagittarius capricorn aquarius pisces".split()
SIGN_PAGES = {"f70v2": "pisces", "f70v1": "aries", "f71r": "aries", "f71v": "taurus", "f72r1": "taurus", "f72r2": "gemini", "f72r3": "cancer", "f72v3": "leo", "f72v2": "virgo", "f72v1": "libra", "f73r": "scorpio", "f73v": "sagittarius"}
STAR_PAGES = ("f68r1", "f68r2", "f68r3")
TAURUS = "taurus tauro taur thawr thaur tawr shor tauros tavros toro touro torel stier taurn taure".split()
PLANTED = ("latin", "german", "hebrew", "arabic", "astrolabe")
READ = Path("crib_read")

Word = tuple[str, ...]
Label = tuple[str, str, tuple[Word, ...]]
Name = tuple[str, str, Word, Word]

LABELS: list[Label] = []
RINGS: list[Label] = []
TEXT: dict[int, list[Word]] = {}
NAMES: dict[str, list[Name]] = {}


def main() -> None:
    load()
    types = {flat(words) for _, _, words in LABELS}
    print(f"  {len(LABELS)} labels on {len({page for page, _, _ in LABELS})} pages, {len(types)} types, {sum(len(t) >= MINIMUM for t in types)} of {MINIMUM}+ glyphs")
    for language, names in NAMES.items():
        kinds = Counter(kind.split(":")[0] for _, kind, _, _ in names)
        print(f"  {language:<16}{len(names):>4} names: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()))

    tasks = [(kind, language, mode, "raw", rep) for language in PLANTED for mode in MODES for kind, reps in (("planted", 3), ("unplanted", 5), ("sparse", 5)) for rep in range(reps)]
    tasks += [(kind, language, mode, form, rep) for language in NAMES for mode in MODES for form in FORMS for kind, reps in (("real", 1), ("words", NULLS), ("matched", NULLS), ("mixed", NULLS)) for rep in range(reps)]
    tasks += [(kind, language, mode, form, rep) for language in NAMES if language != "astrolabe" for mode in MODES for form in FORMS for kind in ("zodiac", "zodiac+ring") for rep in range(DEALS + 1)]
    tasks += [("taurus", reading, name, "raw", 0) for reading in ("doaro", "doary") for name in TAURUS]
    tasks += [("taurus", reading, "", "raw", rep) for reading in ("doaro", "doary") for rep in range(1, 2 * NULLS + 1)]
    results = {}
    with Pool(4) as pool:
        for number, (task, result) in enumerate(pool.imap_unordered(run, tasks, chunksize=2), 1):
            results[task] = result
            if number % 250 == 0:
                print(f"  ... {number}/{len(tasks)}", file=sys.stderr, flush=True)

    rows = ["part\tlanguage\tmode\tform\treal\tnull_words_mean\tnull_words_max\tnull_matched_mean\tnull_matched_max\tnull_mixed_mean\tnull_mixed_max"]
    report_planted(results, rows)
    ranked = report_labels(results, rows)
    report_zodiac(results, rows)
    report_taurus(results)
    report_fits(results)
    Path("label_crib.tsv").write_text("\n".join(rows) + "\n")
    write_samples(results, ranked)


def report_planted(results: dict, rows: list[str]) -> None:
    print("\n== planted signal: a name list written with a random key, one label in five; against Voynich labels alone")
    print(f"  {'language':<12}{'mode':<12}{'planted':>8}{'score':>7}{'names right':>12}{'key right':>10}{'unplanted mean':>16}{'max':>5}")
    for language in PLANTED:
        for mode in MODES:
            empty = [results[("unplanted", language, mode, "raw", rep)]["score"] for rep in range(5)]
            for rep in range(3):
                found = results[("planted", language, mode, "raw", rep)]
                print(f"  {language:<12}{mode:<12}{found['planted']:>8}{found['score']:>7}{found['right']:>12}{found['key right']:>10.0%}{statistics.mean(empty):>16.1f}{max(empty):>5}")
                rows.append(f"planted {rep}\t{language}\t{mode}\traw\t{found['score']}\t{statistics.mean(empty):.1f}\t{max(empty)}\t\t\t\t")
    print(f"\n  sparse: {SPARSE} names written with a random key among all the real labels (5 draws): names right, score; and the real labels alone")
    for language in PLANTED:
        for mode in MODES:
            sparse = [results[("sparse", language, mode, "raw", rep)] for rep in range(5)]
            alone = results[("real", language, mode, "raw", 0)]["score"]
            print(f"  {language:<12}{mode:<12}" + "".join(f"{s['right']:>4}/{SPARSE} {s['score']:>3}" for s in sparse) + f"   alone {alone}")


def report_labels(results: dict, rows: list[str]) -> list[tuple]:
    print(f"\n== real labels against the nulls ({NULLS} draws each): best key score = summed length of labels read as names; sd against the words with the same beginning")
    print(f"  {'language':<16}{'mode':<12}{'form':<8}{'pairs':>6}{'real':>6}{'text words':>16}{'max':>5}{'above':>6}{'same beginning':>16}{'max':>5}{'above':>6}{'shuffled':>14}{'max':>5}{'above':>6}{'sd':>7}")
    ranked = []
    for language in NAMES:
        for mode in MODES:
            for form in FORMS:
                real = results[("real", language, mode, form, 0)]
                null = {kind: [results[(kind, language, mode, form, rep)]["score"] for rep in range(NULLS)] for kind in ("words", "matched", "mixed")}
                sd = (real["score"] - statistics.mean(null["matched"])) / (statistics.pstdev(null["matched"]) or 1)
                ranked.append((sd, language, mode, form))
                print(f"  {language:<16}{mode:<12}{form:<8}{real['pairs']:>6}{real['score']:>6}" + "".join(f"{statistics.mean(n):>10.1f} ±{statistics.pstdev(n):4.1f}{max(n):>5}{sum(v >= real['score'] for v in n):>6}" for n in null.values()) + f"{sd:>+7.1f}")
                rows.append(f"labels\t{language}\t{mode}\t{form}\t{real['score']}\t" + "\t".join(f"{statistics.mean(n):.1f}\t{max(n)}" for n in null.values()))
    for limit in (2, 3):
        print(f"  {sum(sd > limit for sd, *_ in ranked)} of {len(ranked)} rows are more than {limit} sd above the words with the same beginning, {sum(sd < -limit for sd, *_ in ranked)} more than {limit} sd below")
    return sorted(ranked, reverse=True)


def report_zodiac(results: dict, rows: list[str]) -> None:
    print(f"\n== zodiac by sign: signs (of 10) with a label that is the name of the sign or its month, one key; against {DEALS} wrong dealings of the names")
    print(f"  {'language':<16}{'mode':<12}{'form':<8}{'labels':>7}{'wrong mean':>11}{'max':>4}{'above':>6}{'  +ring':>8}{'wrong mean':>11}{'max':>4}{'above':>6}")
    rare = []
    tested = 0
    for language in NAMES:
        if language == "astrolabe":
            continue
        for mode in MODES:
            for form in FORMS:
                line = f"  {language:<16}{mode:<12}{form:<8}"
                for kind in ("zodiac", "zodiac+ring"):
                    found = results[(kind, language, mode, form, 0)]
                    real = found["score"]
                    wrong = [results[(kind, language, mode, form, rep)]["score"] for rep in range(1, DEALS + 1)]
                    above = sum(w >= real for w in wrong)
                    tested += 1
                    line += f"{real // 100:>7}{statistics.mean(w // 100 for w in wrong):>11.1f}{max(wrong) // 100:>4}{above:>6}" + (" " if kind == "zodiac" else "")
                    rows.append(f"{kind}\t{language}\t{mode}\t{form}\t{real}\t{statistics.mean(wrong):.1f}\t{max(wrong)}\t\t\t\t")
                    if above <= DEALS // 40:
                        rare.append(f"  {kind}, {language}, {mode}, {form} ({above}/{DEALS}): " + ", ".join(f"{sign} {word}={name}" for sign, word, name in found["explained"]))
                print(line)
    print(f"  rows where at most {DEALS // 40} of {DEALS} wrong dealings reach the real one: {len(rare)} of {tested}; chance alone gives about {tested * (DEALS // 40 + 1) / (DEALS + 1):.1f}")
    print("\n".join(rare))


def report_taurus(results: dict) -> None:
    print("\n== doaro / doary (f68r3, seven stars) = Taurus: the key put into the other labels of f68r1-3")
    for reading in ("doaro", "doary"):
        null = [results[("taurus", reading, "", "raw", rep)] for rep in range(1, 2 * NULLS + 1)]
        scores = [r["score"] for r in null]
        whole = [r["whole"] for r in null]
        print(f"  {reading}: random keys for the same glyphs ({len(null)}): best extension {statistics.mean(scores):.1f} ± {statistics.pstdev(scores):.1f}, max {max(scores)}; labels read whole {statistics.mean(whole):.1f}")
        for name in TAURUS:
            found = results[("taurus", reading, name, "raw", 0)]
            if not found["fits"]:
                print(f"    {name:<8} does not fit ({found['why']})")
                continue
            print(f"    {name:<8} key {show(found['key'])}; labels read whole {found['whole']}; names read outright: {', '.join(found['outright']) or 'none'}; best extension {found['score']} ({found['language']}; random keys as good or better: {sum(s >= found['score'] for s in scores)}/{len(scores)})")
            print(f"             extension: {', '.join(f'{a}={b}' for a, b in found['explained']) or 'none'}")
            print(f"             f68r1-3: {' '.join(found['reading'])}")


def report_fits(results: dict) -> None:
    print("\n== single fits with repeats (letters, raw): the ten with the most repeats and length, and the nulls")
    fits = sorted((fit for language in NAMES for fit in results[("real", language, "letters", "raw", 0)]["fits"]), reverse=True)[:10]
    for repeats, length, label, name, language in fits:
        level = (repeats, length)
        counts = {kind: [sum(n for language in NAMES for (r, l), n in results[(kind, language, "letters", "raw", rep)]["nice"].items() if (r, l) >= level) for rep in range(NULLS)] for kind in ("words", "matched", "mixed")}
        real = sum(n for language in NAMES for (r, l), n in results[("real", language, "letters", "raw", 0)]["nice"].items() if (r, l) >= level)
        print(f"  {label:<14}= {name:<14}{language:<16}{length} units, {repeats} repeated; as good or better: real {real}, text words {statistics.mean(counts['words']):.1f} (max {max(counts['words'])}), same beginning {statistics.mean(counts['matched']):.1f} (max {max(counts['matched'])}), shuffled {statistics.mean(counts['mixed']):.1f} (max {max(counts['mixed'])})")


def write_samples(results: dict, ranked: list[tuple]) -> None:
    rng = random.Random(5)
    samples = []
    chosen = []
    for _, language, mode, form in ranked:
        if (language, mode) not in {(l, m) for l, m, _ in chosen}:
            chosen.append((language, mode, form))
    for language, mode, form in chosen[:6]:
        found = results[("real", language, mode, form, 0)]
        samples.append((f"real labels; {language}, {mode}, {form}; score {found['score']}; pairs {found['explained']}", found["key"], shaped(LABELS, form), found["explained"]))
    for language, mode, form in chosen[:3]:
        found = results[("matched", language, mode, form, 0)]
        samples.append((f"null, words of the running text with the same length and beginning; {language}, {mode}, {form}; score {found['score']}; pairs {found['explained']}", found["key"], shaped(null_words(0, True), form), found["explained"]))
    for language, mode in (("latin", "letters"), ("arabic", "consonants"), ("astrolabe", "letters")):
        found = results[("planted", language, mode, "raw", 0)]
        glyphs = sorted(found["true key"])
        half = {g: found["true key"][g] for g in rng.sample(glyphs, len(glyphs) // 2)}
        labels = [(f"{number // 30:02d}", "", (label,)) for number, label in enumerate(found["labels"])]
        samples.append((f"planted, {language} names ({mode}) one in five, half of the true key; planted {found['planted']}", half, labels, []))
    rng.shuffle(samples)
    READ.mkdir(exist_ok=True)
    key_lines = []
    for number, (what, key, labels, explained) in enumerate(samples, 1):
        used = {label for label, _ in explained}
        pages = [page for page in dict.fromkeys(page for page, _, _ in labels) if not used or any(p == page and "".join(flat(words)) in used for p, _, words in labels)]
        out = []
        for count, page in enumerate(pages, 1):
            out.append(f"page {count}")
            out += ["  " + " ".join("".join(key.get(g, "?") for g in word) for word in words) for p, _, words in labels if p == page and words]
        (READ / f"sample_{number:02d}.txt").write_text("\n".join(out) + "\n")
        key_lines.append(f"sample_{number:02d}\t{what}\tkey {show(key)}\tpages {' '.join(pages)}")
    Path("crib_read_key.txt").write_text("\n".join(key_lines) + "\n")
    print(f"\n  {len(samples)} samples for blind reading in {READ}/, key in crib_read_key.txt")


def run(task: tuple) -> tuple[tuple, dict]:
    kind, language, mode, form, rep = task
    if kind == "taurus":
        return task, taurus(language, mode, rep)
    if kind.startswith("zodiac"):
        return task, zodiac(language, mode, form, kind == "zodiac+ring", rep)
    rng = random.Random(f"{kind} {language} {mode} {rep}")
    names = named(NAMES[language], mode, MINIMUM)
    if kind in ("planted", "unplanted", "sparse"):
        return task, planted(names, mode, kind, rng)
    source = LABELS if kind == "real" else null_mixed(rep) if kind == "mixed" else null_words(rep, kind == "matched")
    labels = sorted({flat(words) for _, _, words in shaped(source, form)})
    return task, solve([l for l in labels if len(l) >= MINIMUM], names, mode, rng, language if mode == "letters" and form == "raw" else "")


def solve(labels: list[Word], names: list[tuple[str, Word]], mode: str, rng: random.Random, fits_of: str = "", base: dict | None = None) -> dict:
    loose = mode == "two glyphs"
    by_length = {}
    for number, (_, units) in enumerate(names):
        by_length.setdefault(len(units), []).append(number)
    keys, label_of, name_of = [], [], []
    nice = Counter()
    fits = []
    for number, label in enumerate(labels):
        for other in by_length.get(len(label), []):
            key = fit(label, names[other][1], loose)
            if key is None or (base is not None and not agrees(key, base, loose)):
                continue
            keys.append(key)
            label_of.append(number)
            name_of.append(other)
            repeats = len(label) - len(key)
            if fits_of and repeats:
                nice[(repeats, len(label))] += 1
                fits.append((repeats, len(label), "".join(label), names[other][0], fits_of))
    found = cliques(keys, [len(labels[l]) for l in label_of], [label_of, name_of], loose, rng)
    score, picked = found[0] if found else (0, [])
    key = dict(base or {})
    for number in picked:
        key.update(keys[number])
    return {"score": int(score), "pairs": len(keys), "key": key, "explained": [("".join(labels[label_of[n]]), names[name_of[n]][0]) for n in picked], "picked": [(label_of[n], name_of[n]) for n in picked], "nice": nice, "fits": sorted(fits, reverse=True)[:10]}


def fit(label: Word, name: Word, loose: bool) -> dict | None:
    key, back = {}, {}
    for glyph, letter in zip(label, name):
        if key.setdefault(glyph, letter) != letter:
            return None
        held = back.setdefault(letter, {glyph})
        held.add(glyph)
        if len(held) > (2 if loose else 1):
            return None
    return key


def agrees(key: dict, base: dict, loose: bool) -> bool:
    joined = {**base, **key}
    if any(base.get(glyph, letter) != letter for glyph, letter in key.items()):
        return False
    return max(Counter(joined.values()).values()) <= (2 if loose else 1)


def cliques(keys: list[dict], weights: list[int], once: list[list[int]], loose: bool, rng: random.Random) -> list[tuple[float, list[int]]]:
    """
    Sets of pairwise compatible pieces of key with the largest summed weight, grown greedily from seed pairs.
    """
    count = len(keys)
    if not count:
        return []
    glyphs = {g: i for i, g in enumerate(sorted({g for key in keys for g in key}))}
    letters = {a: i for i, a in enumerate(sorted({a for key in keys for a in key.values()}))}
    forward = np.full((count, len(glyphs)), -1, np.int16)
    backward = np.full((count, len(letters)), -1, np.int16)
    uses = np.zeros((count, len(letters), len(glyphs)), bool)
    for row, key in enumerate(keys):
        for glyph, letter in key.items():
            forward[row, glyphs[glyph]] = letters[letter]
            backward[row, letters[letter]] = glyphs[glyph]
            uses[row, letters[letter], glyphs[glyph]] = True
    ok = np.ones((count, count), bool)
    for table in (forward,) if loose else (forward, backward):
        for column in table.T:
            rows = np.flatnonzero(column >= 0)
            values = column[rows]
            ok[np.ix_(rows, rows)] &= values[:, None] == values[None, :]
    for ids in once:
        ids = np.asarray(ids)
        ok &= ids[:, None] != ids[None, :]
    np.fill_diagonal(ok, False)
    weight = np.asarray(weights, np.float32)
    promise = np.concatenate([ok[at : at + 1024] @ weight for at in range(0, count, 1024)]) + weight
    order = [int(n) for n in np.argsort(-promise)]
    seeds = order[: SEEDS // 2] + rng.sample(order[SEEDS // 2 :], min(SEEDS // 2, max(0, count - SEEDS // 2)))
    found = {}
    for seed in seeds:
        picked = grow(seed, ok, weight, promise, uses, loose)
        found[frozenset(picked)] = (float(weight[picked].sum()), picked)
    return sorted(found.values(), key=lambda f: -f[0])[:KEEP]


def grow(seed: int, ok: np.ndarray, weight: np.ndarray, promise: np.ndarray, uses: np.ndarray, loose: bool) -> list[int]:
    picked = [seed]
    mask = ok[seed].copy()
    held = uses[seed].copy()
    while True:
        if loose:
            full = held.sum(1) >= 2
            mask &= ~(uses[:, full] & ~held[full]).any((1, 2))
        candidates = np.flatnonzero(mask)
        if not candidates.size:
            return picked
        if candidates.size > LOOK:
            candidates = candidates[np.argpartition(promise[candidates], -LOOK)[-LOOK:]]
        gains = (ok[candidates] & mask) @ weight + weight[candidates]
        best = int(candidates[gains.argmax()])
        if loose and ((held | uses[best]).sum(1) > 2).any():
            mask[best] = False
            continue
        picked.append(best)
        mask &= ok[best]
        held |= uses[best]


def planted(names: list[tuple[str, Word]], mode: str, kind: str, rng: random.Random) -> dict:
    types = sorted({flat(words) for _, _, words in LABELS if len(flat(words)) >= MINIMUM})
    inventory = [g for g, _ in Counter(g for t in types for g in t).most_common()]
    count = min(len(names), len(types) // SHARE)
    if kind == "unplanted":
        return solve(rng.sample(types, SHARE * count), names, mode, rng)
    sample = rng.sample(range(len(names)), count if kind == "planted" else SPARSE)
    alphabet = sorted({a for n in sample for a in names[n][1]})
    glyphs = rng.sample(inventory, len(inventory))
    write = {letter: [glyph] for letter, glyph in zip(alphabet, glyphs)}
    if mode == "two glyphs":
        for letter, glyph in zip(rng.sample(alphabet, len(alphabet)), glyphs[len(alphabet) :]):
            write[letter].append(glyph)
    true = {glyph: letter for letter, held in write.items() for glyph in held}
    source = {tuple(rng.choice(write[a]) for a in names[n][1]): n for n in sample}
    labels = sorted(set(source) | set(rng.sample(types, (SHARE - 1) * count) if kind == "planted" else types))
    found = solve(labels, names, mode, rng)
    found["planted"] = len(source)
    found["right"] = sum(source.get(labels[l]) == n for l, n in found["picked"])
    found["key right"] = sum(true.get(g) == a for g, a in found["key"].items()) / max(1, len(found["key"]))
    found["true key"] = true
    found["labels"] = rng.sample(labels, len(labels))
    return found


def zodiac(language: str, mode: str, form: str, ring: bool, rep: int) -> dict:
    rng = random.Random(f"zodiac {rep}")
    signs = list(dict.fromkeys(SIGN_PAGES.values()))
    dealt = signs
    while rep and any(a == b for a, b in zip(signs, dealt)):
        dealt = rng.sample(signs, len(signs))
    names = named(NAMES[language], mode, 3, kinds=True)
    loose = mode == "two glyphs"
    keys, sign_of, weights, explained = [], [], [], []
    for number, sign in enumerate(signs):
        words = {flat(w) for page, _, w in shaped(LABELS, form) if SIGN_PAGES.get(page) == sign}
        if ring:
            words |= {word for page, _, w in shaped(RINGS, form) if SIGN_PAGES.get(page) == sign for word in w}
        for word in sorted(words):
            for text, units, kind in names:
                if len(units) != len(word) or dealt[number] not in signs_of(kind):
                    continue
                key = fit(word, units, loose)
                if key is not None:
                    keys.append(key)
                    sign_of.append(number)
                    weights.append(100 + len(word))
                    explained.append((sign, "".join(word), text))
    found = cliques(keys, weights, [sign_of], loose, rng)
    score, picked = found[0] if found else (0, [])
    return {"score": int(score), "explained": [explained[n] for n in picked]}


def signs_of(kind: str) -> set[str]:
    what, _, value = kind.partition(":")
    if what == "sign":
        return {value}
    if what == "month" and value:
        return {SIGNS[(int(value) - 4) % 12], SIGNS[(int(value) - 3) % 12]}
    return set()


def taurus(reading: str, name: str, rep: int) -> dict:
    """
    The key from one reading of the label, put into the star labels of f68r1-3 and grown over every name list.
    """
    rng = random.Random(f"taurus {reading} {rep}")
    label = tuple(label_pages.GLYPHS.findall(reading))
    labels = sorted({flat(words) for page, _, words in LABELS if page in STAR_PAGES} - {label, tuple(label_pages.GLYPHS.findall("doaro"))})
    if rep:
        letters = [a for _, units in named(NAMES["latin"] + NAMES["italian"] + NAMES["astrolabe"], "letters", 1) for a in units]
        base = {}
        for glyph in dict.fromkeys(label):
            base[glyph] = rng.choice([a for a in letters if a not in base.values()])
    else:
        if len(name) != len(label):
            return {"fits": False, "why": f"{len(name)} letters against {len(label)} glyphs"}
        base = fit(label, tuple(name), False)
        if base is None:
            return {"fits": False, "why": "the repeats differ" + (", fits with a letter written two ways" if fit(label, tuple(name), True) else "")}
    read = ["".join(base.get(g, "?") for g in l) for l in labels]
    everything = {"".join(units) for names in NAMES.values() for _, units in named(names, "letters", 1)}
    best = {"score": 0, "explained": [], "language": "none"}
    for language, names in NAMES.items():
        found = solve([l for l in labels if len(l) >= 3], named(names, "letters", 3), "letters", rng, base=base)
        if found["score"] > best["score"]:
            best = {**found, "language": language}
    return {"fits": True, "key": base, "whole": sum("?" not in r for r in read), "outright": [r for r in read if r in everything], "reading": read, "score": best["score"], "explained": best["explained"], "language": best["language"]}


def named(names: list[Name], mode: str, minimum: int, kinds: bool = False) -> list[tuple]:
    out = {}
    for text, kind, letters, skeleton in names:
        units = skeleton if mode == "consonants" else letters
        if len(units) >= minimum and (kinds or units not in out):
            out[(units, kind) if kinds else units] = (text, units, kind) if kinds else (text, units)
    return list(out.values())


def shaped(labels: list[Label], form: str) -> list[Label]:
    if form == "raw":
        return labels
    return [(page, locus, tuple(tuple(MERGE.get(g, g) for g in word) for word in words)) for page, locus, words in labels]


def null_words(rep: int, matched: bool = False) -> list[Label]:
    rng = random.Random(f"words {rep} {matched}")
    pools = {}
    for length, words in TEXT.items():
        for word in rng.sample(words, len(words)):
            pools.setdefault((length, ()), []).append(word)
            if matched:
                pools.setdefault((length, word[:2]), []).append(word)
    out = []
    for page, locus, words in LABELS:
        drawn = []
        for word in words:
            pool = pools.get((len(word), word[:2] if matched else ())) or pools.get((len(word), ()))
            drawn.append(pool.pop() if pool else tuple(rng.sample(word, len(word))))
        out.append((page, locus, tuple(drawn)))
    return out


def null_mixed(rep: int) -> list[Label]:
    rng = random.Random(f"mixed {rep}")
    out = []
    for page, locus, words in LABELS:
        glyphs = list(flat(words))
        rng.shuffle(glyphs)
        cut, at = [], 0
        for word in words:
            cut.append(tuple(glyphs[at : at + len(word)]))
            at += len(word)
        out.append((page, locus, tuple(cut)))
    return out


def flat(words: tuple[Word, ...]) -> Word:
    return tuple(g for word in words for g in word)


def show(key: dict) -> str:
    return " ".join(f"{glyph}={letter}" for glyph, letter in sorted(key.items()))


def normalize(text: str) -> Word:
    text = unicodedata.normalize("NFD", text.lower()).translate(FOLD)
    return tuple(c for c in text if c.isalpha() and not unicodedata.combining(c))


def load() -> None:
    pages = label_pages.read()
    labelled = set()
    for page in pages.values():
        for line in page.lines:
            if not line.words:
                continue
            if page.section == "Z" or (page.section in "AC" and ASTRO.match(page.name)):
                if line.kind.startswith("L"):
                    LABELS.append((page.name, line.locus, tuple(line.words)))
                    labelled.update(line.words)
                elif line.kind == "Cc":
                    RINGS.append((page.name, line.locus, tuple(line.words)))
    words = {word for page in pages.values() for line in page.lines if line.kind.startswith("P") for word in line.words}
    for word in sorted(words - labelled):
        TEXT.setdefault(len(word), []).append(word)
    for path in sorted(Path("names").glob("*.tsv")):
        rows = [line.split("\t") for line in path.read_text().splitlines()[1:] if line.strip()]
        NAMES[path.stem] = [(name, kind, normalize(name), normalize(skeleton) or tuple(c for c in normalize(name) if c not in VOWELS)) for name, kind, _, skeleton in rows]


if __name__ == "__main__":
    main()
