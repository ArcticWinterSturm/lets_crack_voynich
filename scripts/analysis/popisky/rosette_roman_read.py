"""
The map read under the settings where ddss{sh}x is a Roman numeral (RemoteFox 26 Oct 2026, after
rosette_known_text's post hoc roman(): 2 of 340 (sigma, step) under the strict machine write it from ccxxxv or
ccccxv). For the eyes only, no statistic: under every such setting (sigma, step, alphabet) every label of the map,
the left column with his readings and the texts around the clock are read back to their plaintexts (all of them
when there are several), and the same under two random settings so that the noise is visible beside.

Machine   rosette_known_text's strict one: tolerance 0, the row element alone for a sign the row carries (marks of
          rings 1, 3, 4 only for s, sh, a-family and whole items); same mode (a repeated piece from one element).
Readings  the plaintext letters are the 17 row letters (u = v, s = x, c = k, i = j = y, f = p).

Changes   30 Oct 2026 (battery, phase 3a): run(sources) for the battery, the labels from its setting (the
          transcription; the labels are cut from the written EVA by rosette_known_text, the alphabet profile does
          not reach them).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/popisky/rosette_roman_read.py > rosette_roman_read_run.txt
"""

from __future__ import annotations

import sys
import random
import statistics
from box.control import streams
from box.plaintext import latin17
from analysis.popisky import rosette_known_text as kt
from analysis.popisky import rosette_path_reverse as rp

from box import result
from box import sources

COST = "light"
ALPHABET_AWARE = False
SEED = 2613
SHOW = 12
HIS_COLUMN = {
    "fRos.6": (("darshedy", "darchedy"),),
    "fRos.8": (("doy", "day", "soeedoy"), ("olal",)),
    "fRos.9": (("dchor",), ("orasy", "orary")),
    "fRos.10": (("sairodam",),),
    "fRos.113": (("sar",), ("odaiin",), ("or",)),
    "fRos.115": (("oteoly",),),
}
FIRST = ("fRos.3", "fRos.4", "fRos.5", "fRos.6", "fRos.7", "fRos.8", "fRos.9", "fRos.10", "fRos.112", "fRos.113", "fRos.114", "fRos.115")


def main() -> None:
    read_map(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: how many settings make ddss{sh}x a numeral, and how many plaintexts a label gets under them and at random."""
    labels, settings, counts, banner = read_map(setting)
    cut = sum(1 for label in labels if label.segs)
    roman = [statistics.fmean(found) for why, found in counts if not why.startswith("random") and found]
    random_ = [statistics.fmean(found) for why, found in counts if why.startswith("random") and found]
    numerals = ", ".join(f"`{numeral}`" for *_, numeral in settings)
    numbers = [
        result.Number("labels", len(labels), "", "popisků mapy"),
        result.Number("cut", cut, "", "popisků, které kolo rozřeže"),
        result.Number("roman settings", len(settings), "", "nastavení, pod kterými je `ddss{sh}x` římské číslo"),
        result.Number("readings roman", statistics.fmean(roman) if roman else float("nan"), "", "otevřených textů na popisek pod nastaveními čísla"),
        result.Number("readings random", statistics.fmean(random_) if random_ else float("nan"), "", "otevřených textů na popisek pod dvěma náhodnými nastaveními"),
    ]
    return result.Result(
        name="rosette_roman_read",
        title="Mapa růžic čtená pod nastaveními, kde je `ddss{sh}x` římské číslo",
        question="Co napíše kolo f57v z ostatních popisků mapy růžic pod nastaveními (přísný stroj), pod kterými je `ddss{sh}x` římské číslo?",
        sentence=f"`ddss{{sh}}x` je římské číslo pod {len(settings)} nastaveními ({numerals}); {cut} z {len(labels)} popisků kolo rozřeže a pod nimi dostane popisek průměrně {result.czech(numbers[3].value)} otevřených textů, pod dvěma náhodnými nastaveními {result.czech(numbers[4].value)} (čtení ve výpisu, ke čtení očima).",
        numbers=tuple(numbers),
        null="žádná; vedle dvě náhodná nastavení, aby byl vidět šum",
        check=result.Check(None, "žádná, popis ke čtení očima."),
        verdict=result.DESCRIPTION,
        reads="popisky (lokusy L) jako zapsané EVA rozřezané rosette_known_text (profil abecedy se neuplatní), jeho čtení levého sloupce a fRos.14, fRos.112, fRos.114 pevně ze skriptu",
        banner=banner,
    )


def read_map(setting: sources.Sources) -> tuple[list[kt.Label], list[tuple[int, int, int, int, str]], list[tuple[str, list[int]]], str]:
    """The labels, the settings that make ddss{sh}x a numeral, every reading printed; per setting the plaintexts per cut label."""
    rng = random.Random(streams.salted_seed(SEED))
    wheel = kt.machine(rp.Wheel.load(), 0, True)
    bits = kt.place_bits(wheel)
    text = setting.pages(kind="L")
    groups = kt.zl_groups()
    his = {**kt.HIS_READINGS, **HIS_COLUMN}
    labels = [kt.Label.of(w, wheel, groups) for w in text.words() if w.page == "fRos" and w.locus not in his]
    labels += [kt.Label.his(locus, variants, wheel, groups) for locus, words in his.items() for variants in words]
    labels.sort(key=lambda l: (l.locus not in FIRST, FIRST.index(l.locus) if l.locus in FIRST else 0, l.group, int(l.locus.split(".")[1])))
    banner = sources.banner(text)
    print(banner)
    print(f"strict machine (tolerance 0, row element first); labels {len(labels)}, the wheel cuts {sum(1 for l in labels if l.segs)}")
    suspect = next(l for l in labels if l.locus == kt.SUSPECT)
    settings = roman_settings(wheel, bits, suspect)
    print(f"{suspect.written} ({suspect.locus}) is a Roman numeral under {len(settings)} settings (sigma, step, alphabet): " + "; ".join(f"sigma {s} step {kt.STEP_LIST[t]} origin {latin17.LETTERS17[o]} {'cw' if d == 1 else 'ccw'} = {n}" for s, t, o, d, n in settings))
    counts = []
    for sigma, step, origin, direction, numeral in settings:
        counts.append(read_all(wheel, bits, labels, sigma, step, origin, direction, f"ddss{{sh}}x = {numeral}"))
    for k in range(2):
        sigma, step = rng.randrange(68), rng.randrange(len(kt.STEP_LIST))
        origin, direction = kt.ALPHABETS[rng.randrange(len(kt.ALPHABETS))]
        counts.append(read_all(wheel, bits, labels, sigma, step, int(origin), int(direction), f"random setting {k + 1} for comparison"))
    return labels, settings, counts, banner


def roman_settings(wheel: rp.Wheel, bits, suspect: kt.Label) -> list[tuple[int, int, int, int, str]]:
    out = []
    for sigma in range(68):
        for step in range(len(kt.STEP_LIST)):
            base = kt.plaintexts(wheel, bits, suspect.segs[0], (sigma, step), cap=1000)
            for origin, direction in kt.ALPHABETS:
                for word in base:
                    text = transform(word, int(origin), int(direction))
                    if kt.ROMAN.match(text):
                        out.append((sigma, step, int(origin), int(direction), text))
    return out


def transform(base: str, origin: int, direction: int) -> str:
    """A base plaintext (alphabet origin a, clockwise) under another alphabet."""
    return "".join(latin17.LETTERS17[(direction * (latin17.LETTERS17.index(x) - origin)) % 17] for x in base)


def readings(wheel: rp.Wheel, bits, label: kt.Label, sigma: int, step: int, origin: int, direction: int) -> list[str]:
    found: dict[str, None] = {}
    for seg in label.segs:
        for word in kt.plaintexts(wheel, bits, seg, (sigma, step), cap=1000):
            found.setdefault(transform(word, origin, direction), None)
    return list(found)


def read_all(wheel: rp.Wheel, bits, labels: list[kt.Label], sigma: int, step: int, origin: int, direction: int, why: str) -> tuple[str, list[int]]:
    """Every label read under one setting, printed; returns why and the number of plaintexts of every cut label."""
    lines = [f"\n== sigma {sigma} step {kt.STEP_LIST[step]} alphabet origin {latin17.LETTERS17[origin]} {'cw' if direction == 1 else 'ccw'} ({why})"]
    lines.append("  left column and the clock first, then the map by ZL group; a label -> its plaintexts (count, the first ones)")
    group = None
    counts = []
    for label in labels:
        head = "column/clock" if label.locus in FIRST else f"group {label.group}"
        if head != group:
            group = head
            lines.append(f"  -- {head}")
        if not label.segs:
            lines.append(f"    {label.written:14} ({label.locus}): the wheel does not cut it")
            continue
        got = readings(wheel, bits, label, sigma, step, origin, direction)
        counts.append(len(got))
        lines.append(f"    {label.written:14} ({label.locus}): {len(got):4} readings: {' '.join(got[:SHOW])}{' ...' if len(got) > SHOW else ''}")
    print("\n".join(lines))
    return why, counts


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
