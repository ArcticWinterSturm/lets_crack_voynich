"""
Floor 4 with the readings RemoteFox dictated letter by letter (17 Oct 2026) instead of the 300 readings of
kostra_inscription.py: word 1 [uacdj][ea][nu], word 2 m[uv][os], word 3 [gca][lI][ea][fp] (1 920 readings); word 2
with the struck zero read as an abbreviation sign, 1..3 unknown letters (m[uv] + Z | ZY | ZYX, 2 880 readings).
The zero as a sign of its own gives the same patterns as o / s (each stands once) and is not run apart.

Patterns  the key is unknown, so a reading matters only through which of its places hold the same letter (same
          letter = same item, different letters = different items): the readings fold into patterns of equality
          (main 41, abbreviation 123), the search runs once per pattern and the run prints which readings each
          pattern stands for. An upper-case letter of a pattern is an unknown letter: the same one is the same item,
          it may be any letter (also a known one), so unknowns stay out of the injectivity.
Mode      words: Latin word i -> group i of the target, as kostra_inscription.py; merged: the reading run together
          against the target run together (one group).
Everything else (targets ykeeschem / ykeischem, configurations, controls, nulls on composing configurations: 3
shuffled wheels, 5 random targets) is kostra_inscription.py's; nothing of the Stateful Wheel is left out here.

Queue     `kostra_p4v: --job NAME --set main|abbr --mode words|merged --ring R ...` (one device per job);
          rows: --write-jobs (data/kostra_p4v_jobs.txt), main first, abbr last.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription_variants.py --set main --mode words --check
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription_variants.py --write-jobs
"""

from __future__ import annotations

import sys
import argparse
import itertools
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402

FAMILY = "kostra_p4v"
W1 = tuple(a + b + c for a in "uacdj" for b in "ea" for c in "nu")
W2 = {"main": tuple("m" + u + o for u in "uv" for o in "os"), "abbr": tuple("m" + u + z for u in "uv" for z in ("Z", "ZY", "ZYX"))}
W3 = tuple(a + b + c + d for a in "gca" for b in "lI" for c in "ea" for d in "fp")
UNKNOWN = "XYZ"
JOBS = ki.DATA / "kostra_p4v_jobs.txt"


def canonical(reading: tuple[str, ...]) -> tuple[str, ...]:
    names: dict[str, str] = {}
    out = []
    for word in reading:
        out.append("".join(c if c in UNKNOWN else names.setdefault(c, "abcdefghijklmnopqrstuvw"[len(names)]) for c in word))
    return tuple(out)


def patterns(which: str) -> dict[tuple[str, ...], list[str]]:
    out: dict[tuple[str, ...], list[str]] = {}
    for r in itertools.product(W1, W2[which], W3):
        out.setdefault(canonical(r), []).append(" ".join(r))
    return out


def key_search(device, sk, starts, step_in_word, reading, options) -> str:
    """ki.key_search with the unknowns (upper case) left out of the matching."""
    n = device.n_settings
    budget = [ki.NODES]
    everything = frozenset(range(device.n_items))
    silent = [frozenset(x) for x in device.silent]

    def go(g, cores, p, j, domains):
        budget[0] -= 1
        if budget[0] < 0:
            return None
        if g == len(reading):
            return ki.distinct_items({k: v for k, v in domains.items() if k not in UNKNOWN})
        word, variant = reading[g], cores[g]
        if j == len(word):
            return go(g + 1, cores, 0, 0, domains) if p == len(variant.core) else False
        s = (starts[g] + j * step_in_word) % n
        letter = word[j]
        domain = domains.get(letter, everything)
        index = device.by_piece[s]
        moves = []
        for length in range(min(device.longest, len(variant.core) - p), 0, -1):
            found = domain.intersection(index.get(kostra.piece_key(variant.core, p, length, variant), ()))
            if found:
                moves.append((length, frozenset(found)))
        if sk.empty and (found := domain & silent[s]):
            moves.append((0, found))
        undecided = False
        for length, narrowed in moves:
            result = go(g, cores, p + length, j + 1, domains | {letter: narrowed})
            if result:
                return True
            undecided |= result is None
        return None if undecided else False

    undecided = False
    for cores in itertools.product(*options):
        result = go(0, cores, 0, 0, {})
        if result:
            return "yes"
        undecided |= result is None
    return "open" if undecided else "no"


def fits(device, sk, reading) -> bool:
    return len({c for c in "".join(reading) if c not in UNKNOWN}) <= len(device.writing if sk.empty else device.always)


def install(which: str, mode: str) -> dict:
    """Point kostra_inscription at the patterns (and the merged targets)."""
    table = patterns(which)
    keys = list(table) if mode == "words" else [("".join(k),) for k in table]
    ki.FAMILY = FAMILY
    ki.UNKNOWN = UNKNOWN
    ki.readings = lambda: keys
    ki.key_search = key_search
    ki.fits = fits
    ki.rosetta_covers = lambda sk, reading: False
    ki.print_rules = lambda: None
    if mode == "merged":
        ki.TARGETS = {k: ("".join(v),) for k, v in ki.TARGETS.items()}
        plain = ki.null_targets
        ki.null_targets = lambda fold, rng: [[tuple(g for w in t for g in w)] for t in plain(fold, rng)]
    return table


def write_jobs() -> None:
    rows = [f"{FAMILY}: --job {FAMILY}_check --set main --mode words --ring 2 --cut 23 --family copy --out 4 --emit whole --check"]
    for which in ("main", "abbr"):
        for mode in ("words", "merged"):
            rows += [p1.device_row(FAMILY, v, f"--set {which} --mode {mode}", f"_{which}_{mode}") for v in kostra.device_variants()]
    JOBS.write_text(f"# kostra_inscription_variants.py: the control first, then device x (main words, main merged, abbr words, abbr merged), abbr last\n" + "\n".join(rows) + "\n")
    print(f"{len(rows)} job rows into {JOBS}")


def main() -> None:
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--set", dest="which", choices=tuple(W2), default="main")
    p.add_argument("--mode", choices=("words", "merged"), default="words")
    p.add_argument("--write-jobs", action="store_true")
    mine, rest = p.parse_known_args()
    if mine.write_jobs:
        write_jobs()
        return
    sys.argv = [sys.argv[0], *rest]
    table = install(mine.which, mine.mode)
    print(f"== floor 4 with dictated readings: set {mine.which}, mode {mine.mode}: {sum(map(len, table.values()))} readings in {len(table)} patterns", flush=True)
    for k, rs in table.items():
        print(f"   pattern {' '.join(k)}: {len(rs)} readings, e.g. {', '.join(rs[:3])}", flush=True)
    args = ki.parse_args()
    if args.job == "kostra_p4_local":
        args.job = f"{FAMILY}_local"
    ki.lamac.install_stop()
    ki.run(args)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
