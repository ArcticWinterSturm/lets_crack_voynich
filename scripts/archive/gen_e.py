"""
A recipe a scribe could follow: the content-free procedure written as explicit rules and small tables.

gen_d takes its word shapes from a glyph model trained on the text; that is not something a person does.
Here every step is a rule or a table of a few dozen entries (the tables are counted on Voynich B, so the
recipe is "what the scribes did", stated as a procedure, not a fit of free parameters):

1. Core. With chance REUSE write again one of the last NEAR words of this paragraph (its core and ending;
   the beginning is chosen anew). With chance ECHO take the core of one of the last three words. Otherwise
   take a core from the stock (the STOCK most common cores), preferring the ones in favour on this sheet;
   with chance FRESH improvise: put one more glyph (one that occurs in stock cores) somewhere into it.
2. Ending. From the table "ending by core" (stock cores have their own row, the rest share one),
   preferring the endings in favour on this sheet; the last word of a line uses the line-end table.
3. The word must sit well after the previous one: first glyph by the last glyph of the previous word
   (table of lifts), then the beginning (qo, o, d, y, s, nothing) from the table "beginning by the previous
   last glyph and the first glyph of the core"; at the start of a line the table of line starts is used, and
   a first glyph equal to the first glyph of the line above is refused with chance VERTICAL.
4. With chance GLUE the space after the word is left out (two words written as one).
5. First line of a paragraph: the first word gets a gallows in front; inside that line kch is written pch
   and ckh is written cph with chance P_FIRST. p never stands before e.
6. Sheet: every SHEET words new favours are drawn for endings and for first glyphs of cores; in between,
   one favour is forgotten and drawn anew every DRIFT words.
7. Restraints seen by blind readers of the first version: the same word at most twice in a row and seldom
   more than twice in a line; -am only at the end of a line, now and then a -g there; cores with p kept to
   the first line of a paragraph; an improvised glyph never doubles its neighbour.

Scored with the 21 facts of facts.py and with the unit tests of the night of 2 Oct 2026 (repeated runs
against the shuffled line, ending kept by a rare core, same first glyph under the line above, echo of
cores, glued one-off words).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/gen_e.py [grid]
"""

from __future__ import annotations

import sys
import math
import random
import itertools
import statistics
from pathlib import Path
from facts import FACTS
from facts import score
from collections import Counter
from repeats import covered
from lines import voynich_paragraphs
from word_parts import split
from collections import defaultdict
from multiprocessing import Pool

SHEET = 1100
STOCK = 60
NEAR = 12
DRIFT = 120
SAFE = ("e", "o", "d", "ch", "l", "k")
P_FIRST = 0.7
BEST = (0.10, 0.012, 0.5, 0.35, 0.17, 0.12)
GRID = {"echo": (0.10,), "glue": (0.025, 0.035), "taste": (0.5,), "vertical": (0.6,), "reuse": (0.12, 0.17), "fresh": (0.03, 0.05, 0.08)}

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def main() -> None:
    template = voynich_paragraphs("B")
    if len(sys.argv) > 1 and sys.argv[1] == "grid":
        configs = list(itertools.product(*GRID.values()))
        with Pool(4) as pool:
            for config, (passed, failed, extra) in zip(configs, pool.map(run, configs)):
                print(f"  echo {config[0]} glue {config[1]} taste {config[2]} vertical {config[3]} reuse {config[4]} fresh {config[5]}  {passed}/{len(FACTS)}  " + " ".join(f"{v:.2f}" for v in extra) + f"   fails: {failed}", flush=True)
        return

    if len(sys.argv) > 1 and sys.argv[1] == "recipe":
        write_recipe(template)
        return

    reference = score(template)
    print("  unit tests of 2 Oct: repeated runs of 3 written / line shuffled; rare core keeps its ending (x chance); same first glyph under the line above; same core in neighbours / if independent; one-off words that are two common words")
    print(f"  {'Voynich B':<28}" + "  ".join(f"{v:.2f}" for v in unit_tests(template)))
    for seed in (101, 7, 8):
        text = generate(template, random.Random(seed), *BEST)
        results = score(text)
        print(f"  {'recipe, seed ' + str(seed):<28}" + "  ".join(f"{v:.2f}" for v in unit_tests(text)) + f"   facts {sum(ok for _, ok in results.values())}/{len(FACTS)}; fails: " + ", ".join(f"{name} {value:.3f} (B {reference[name][0]:.3f})" for name, (value, ok) in results.items() if not ok))


def run(config: tuple) -> tuple[int, str, list[float]]:
    text = generate(voynich_paragraphs("B"), random.Random(101), *config)
    results = score(text)
    return sum(ok for _, ok in results.values()), ", ".join(f"{name} {value:.3f}" for name, (value, ok) in results.items() if not ok), unit_tests(text)


def tables(template: Text) -> dict:
    cores = Counter()
    ending_by_core = defaultdict(Counter)
    ending_all = Counter()
    ending_final = Counter()
    begin = defaultdict(Counter)
    lift_pairs = Counter()
    lasts = Counter()
    firsts = Counter()
    line_start = Counter()
    first_gallows = Counter()
    p_in_first = [0, 0]
    for paragraph in template:
        for number, line in enumerate(paragraph):
            previous = "^"
            for position, word in enumerate(line):
                if number == 0 and position == 0 and len(word) > 1 and word[0] in ("p", "k"):
                    first_gallows[word[0]] += 1
                    word = word[1:]
                prefix, core, ending = split(word)
                stem = core + ending
                if not stem:
                    continue
                cores[core] += 1
                ending_by_core[core][ending] += 1
                ending_all[ending] += 1
                if position == len(line) - 1:
                    ending_final[ending] += 1
                begin[previous, stem[0]][prefix] += 1
                if previous != "^":
                    lift_pairs[previous, stem[0]] += 1
                    lasts[previous] += 1
                    firsts[stem[0]] += 1
                elif number > 0:
                    line_start[(prefix + stem)[0]] += 1
                if number == 0 and core[:1] in (("p",), ("k",)):
                    p_in_first[core[0] == "p"] += 1
                previous = word[-1]
    total = sum(lift_pairs.values())
    stock = [core for core, _ in cores.most_common(STOCK)]
    glyph_counts = Counter(g for core in stock for g in core)
    return {
        "stock": stock,
        "glyphs": list(glyph_counts),
        "glyph_weights": list(glyph_counts.values()),
        "weights": [cores[core] for core in stock],
        "ending_by_core": ending_by_core,
        "ending_all": ending_all,
        "ending_final": Counter({e: c for e, c in ending_final.items() if e}),
        "begin": begin,
        "lift": {key: count * total / (lasts[key[0]] * firsts[key[1]]) for key, count in lift_pairs.items()},
        "first_gallows": first_gallows,
        "p_line": p_in_first[1] / max(sum(p_in_first), 1),
    }


def generate(template: Text, rng: random.Random, echo: float, glue: float, taste_width: float, vertical: float, reuse: float, fresh: float, plant: tuple[list[str], float] | None = None) -> Text:
    """
    With `plant` = (plain words, share): at that share of places the core is set by the first letter of the next plain word.
    """
    t = tables(template)
    source = iter(plant[0]) if plant else None
    letters = {}
    output = []
    written = 0
    taste: dict = {}
    for paragraph in template:
        new_paragraph = []
        above = None
        history: list[tuple[Word, Word]] = []
        for number, line in enumerate(paragraph):
            out: list[Word] = []
            recent: list[Word] = []
            previous = "^"
            for position in range(len(line)):
                if written % SHEET == 0:
                    taste = {}
                elif written % DRIFT == 0 and taste:
                    del taste[rng.choice(list(taste))]
                written += 1
                final = position == len(line) - 1
                planted = None
                if source is not None and rng.random() < plant[1]:
                    letter = next(source)[0]
                    if letter not in letters:
                        letters[letter] = t["stock"][len(letters) % STOCK]
                    planted = letters[letter]
                for _ in range(60):
                    draw = rng.random()
                    if planted is not None:
                        core = planted
                        row = t["ending_final"] if final and rng.random() < 0.5 else t["ending_by_core"].get(core) or t["ending_all"]
                        ending = rng.choices(list(row), weights=list(row.values()))[0]
                    elif history and draw < reuse:
                        core, ending = rng.choice(history[-NEAR:])
                    else:
                        if recent and draw < reuse + echo:
                            core = rng.choice(recent[-3:])
                        else:
                            core = rng.choices(t["stock"], weights=t["weights"])[0]
                            if rng.random() < fresh:
                                place = rng.randrange(1, len(core) + 1) if core else 0
                                extra = rng.choice(SAFE)
                                if extra not in core[max(place - 1, 0) : place + 1]:
                                    core = core[:place] + (extra,) + core[place:]
                        row = t["ending_final"] if final and rng.random() < 0.8 else t["ending_by_core"].get(core) or t["ending_all"]
                        ending = rng.choices(list(row), weights=list(row.values()))[0]
                    stem = core + ending
                    if len(stem) == 1 and rng.random() < 0.6:
                        continue
                    if ending == ("a", "m") and not final and rng.random() < 0.9:
                        continue
                    if "p" in core and number > 0 and rng.random() < 0.8:
                        continue
                    if len(out) >= 2 and out[-1][-len(stem):] == stem and out[-2][-len(stem):] == stem:
                        continue
                    if sum(1 for w in out if w[-len(stem):] == stem) >= 2 and rng.random() < 0.8:
                        continue
                    if not stem:
                        continue
                    liking = liked(taste, ("e", ending), taste_width, rng) * (liked(taste, ("c", core[:1]), taste_width, rng) if core else 0.6)
                    fit = 1.0 if previous == "^" else min(t["lift"].get((previous, stem[0]), 0.2) / 3, 1)
                    if rng.random() >= fit * liking:
                        continue
                    options = t["begin"].get((previous, stem[0])) or Counter({(): 1})
                    prefix = rng.choices(list(options), weights=list(options.values()))[0]
                    word = prefix + stem
                    if position == 0 and above and word[0] == above and rng.random() < vertical:
                        continue
                    break
                if number == 0 and rng.random() < P_FIRST:
                    if core[:2] == ("k", "ch"):
                        word = prefix + ("p",) + core[1:] + ending
                    elif "ckh" in core:
                        word = prefix + tuple("cph" if g == "ckh" else g for g in core) + ending
                if number == 0 and position == 0:
                    gallows = rng.choices(list(t["first_gallows"]), weights=list(t["first_gallows"].values()))[0]
                    word = (gallows,) + (stem[1:] if stem[0] in ("k", "p") else stem)
                if position == 0:
                    above = word[0]
                if final and len(line) > 3 and rng.random() < 0.02:
                    word = word + ("g",)
                recent.append(core)
                history.append((core, ending))
                previous = word[-1]
                if out and rng.random() < glue and len(out[-1]) + len(word) <= 12:
                    out[-1] = out[-1] + word
                else:
                    out.append(word)
            new_paragraph.append(out)
        output.append(new_paragraph)
    return output


def write_recipe(template: Text) -> None:
    """
    The recipe with its tables in readable form, and a sample next to the real text: ../docs/gramatika/navod_pisare.md.
    """
    t = tables(template)
    show = lambda glyphs: "".join(glyphs) or "∅"
    total = sum(t["weights"])
    out = ["# Návod pro písaře: tabulky a ukázka", "", '> !! **Tohle je model naučený na rukopisu, ne nezávislý postup.** Všechny tabulky níž jsou odečtené z textu rukopisu, takže návod je v podstatě řetěz „co po čem“ naučený na jazyce B. Že pak sedí na statistiky rukopisu líp než kterákoli šifra (25 až 30 měr z 36; nejlepší šifry nad skutečným textem 16 až 20, typický stroj 10 až 11; [výsledky strojů](../system/vysledky_stroju.md)), je přirozené a není to doklad, že rukopis vznikl bez obsahu. V té škále je to tolik co jiná část rukopisu (druhá půlka jazyka B proti rozsahu z první, tedy jiná ruka a oddíl: 21 až 28) a o 6 až 11 měr míň než vzorek téhož textu (každá druhá stránka: 36 z 36). Zajímavé je to, co mu chybí, i když je z toho textu postavený: slova psaná jednou, vzácná slova na začátku řádku a to, že se rukopis nedrží svých slov tak jako návod (návod se k vlastním slovům vrací mnohem víc). Tyhle vlastnosti se z četností tvarů slov opsat nedají; musí pocházet z něčeho jiného. A text návodu čtenáři od rukopisu poznají, osm z devíti.', "", "Generuje `scripts/gen_e.py recipe` z odstavců jazyka B (volné varianty sloučené: `t` jako `k`, `f` jako `p`, `sh` jako `ch`, `aiin` jako `ain`). Pravidla jsou v ranním updatu; tady jsou tabulky, podle kterých se losuje, a ukázka.", ""]
    out += ["## Zásoba jader", "", f"{STOCK} nejčastějších jader; číslo je podíl mezi nimi v procentech.", "", " ".join(f"`{show(core)}` {100 * weight / total:.1f}" for core, weight in zip(t["stock"], t["weights"])), ""]
    endings = [e for e, _ in t["ending_all"].most_common()]
    out += ["## Koncovka podle jádra (procenta v řádku)", "", "| jádro | " + " | ".join(f"`{show(e)}`" for e in endings) + " |", "|---|" + "---|" * len(endings)]
    for core in t["stock"][:14]:
        row = t["ending_by_core"][core]
        size = sum(row.values())
        out.append(f"| `{show(core)}` | " + " | ".join(f"{100 * row[e] / size:.0f}" for e in endings) + " |")
    size = sum(t["ending_all"].values())
    out.append("| ostatní | " + " | ".join(f"{100 * t['ending_all'][e] / size:.0f}" for e in endings) + " |")
    size = sum(t["ending_final"].values())
    out.append("| poslední slovo řádku | " + " | ".join(f"{100 * t['ending_final'][e] / size:.0f}" for e in endings) + " |")
    out += ["", "## Začátek slova podle posledního znaku předchozího slova a prvního znaku jádra (procenta)", "", "`^` = začátek řádku. Jen kombinace s aspoň 40 případy.", "", "| po | před | nic | `o` | `qo` | `d` | `y` | `s` | `q` |", "|---|---|---|---|---|---|---|---|---|"]
    prefixes = [(), ("o",), ("q", "o"), ("d",), ("y",), ("s",), ("q",)]
    for (previous, first), row in sorted(t["begin"].items(), key=lambda kv: (kv[0][0] != "^", kv[0])):
        size = sum(row.values())
        if size >= 40:
            out.append(f"| `{previous}` | `{first}` | " + " | ".join(f"{100 * row[p] / size:.0f}" for p in prefixes) + " |")
    out += ["", "## Jak dobře sedí první znak slova po posledním znaku předchozího (násobek náhody)", ""]
    lasts = sorted({k[0] for k in t["lift"]})
    firsts = [g for g in ("k", "ch", "o", "a", "d", "e", "l", "r", "s", "y", "p", "ckh") if any((l, g) in t["lift"] for l in lasts)]
    out += ["| po \\ první znak | " + " | ".join(f"`{g}`" for g in firsts) + " |", "|---|" + "---|" * len(firsts)]
    for last in lasts:
        if sum((last, g) in t["lift"] for g in firsts) >= 6:
            out.append(f"| `{last}` | " + " | ".join(f"{t['lift'].get((last, g), 0):.1f}" for g in firsts) + " |")
    size = sum(t["first_gallows"].values())
    out += ["", "## První řádek odstavce", "", "Gallows před prvním slovem: " + ", ".join(f"`{g}` {100 * c / size:.0f} %" for g, c in t["first_gallows"].most_common()) + f". Uvnitř prvního řádku se `k` v jádru píše jako `p` s šancí {100 * t['p_line']:.0f} %.", ""]
    fake = generate(template, random.Random(8), *BEST)
    out += ["## Ukázka: vlevo rukopis (první odstavce B), vpravo návod", "", "```"]
    for real_p, fake_p in list(zip(template, fake))[:4]:
        for real_line, fake_line in zip(real_p, fake_p):
            out.append(f"{' '.join(''.join(w) for w in real_line):<70} | {' '.join(''.join(w) for w in fake_line)}")
        out.append("")
    out += ["```", ""]
    Path("../docs/gramatika/navod_pisare.md").write_text("\n".join(out) + "\n")
    print("\n".join(out[-34:]))


def liked(taste: dict, key: tuple, width: float, rng: random.Random) -> float:
    if key not in taste:
        taste[key] = min(math.exp(rng.gauss(-width, width)), 1.0)
    return taste[key]


def unit_tests(text: Text) -> list[float]:
    rng = random.Random(131)
    lines = [line for p in text for line in p]
    flat = [w for line in lines for w in line][:10_000]
    mixed = [w for line in lines for w in rng.sample(line, len(line))][:10_000]
    words = [w for line in lines for w in line]
    parts = [split(w) for w in words]

    places = defaultdict(list)
    for index, (_, core, ending) in enumerate(parts):
        if len(core) >= 2:
            places[core].append((index // SHEET, ending))
    same = total = 0
    pool = Counter()
    for occurrences in places.values():
        if 2 <= len(occurrences) <= 6:
            pool.update(e for _, e in occurrences)
            for i in range(len(occurrences)):
                for j in range(i + 1, len(occurrences)):
                    if occurrences[i][0] != occurrences[j][0]:
                        total += 1
                        same += occurrences[i][1] == occurrences[j][1]
    chance = sum((c / sum(pool.values())) ** 2 for c in pool.values()) if pool else 1.0

    starts = [(p[i - 1][0][0], p[i][0][0]) for p in text for i in range(2, len(p)) if p[i] and p[i - 1]]
    core_pairs = [(split(a)[1], split(b)[1]) for line in lines for a, b in zip(line, line[1:]) if split(a)[2] and split(b)[0] and split(a)[1] and split(b)[1]]
    left = Counter(a for a, _ in core_pairs)
    right = Counter(b for _, b in core_pairs)
    independent = sum(left[c] * right[c] for c in left) / max(len(core_pairs), 1) ** 2

    counts = Counter(words)
    common = {w for w, c in counts.items() if c >= 5}
    hapax = [w for w, c in counts.items() if c == 1]
    glued = sum(any(w[:i] in common and w[i:] in common for i in range(1, len(w))) for w in hapax) / max(len(hapax), 1)
    return [
        covered(flat, 3),
        covered(mixed, 3),
        same / max(total, 1) / chance,
        sum(a == b for a, b in starts) / max(len(starts), 1),
        sum(a == b for a, b in core_pairs) / max(len(core_pairs), 1),
        independent,
        glued,
    ]


if __name__ == "__main__":
    main()
