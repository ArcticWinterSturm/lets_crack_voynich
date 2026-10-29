"""
Floor 4 of the stateful breaker with the skeleton of the wheel (kostra.py): the inscription of f66r as a TEST of the
hypothesis, not a filter (nothing is ruled out here). Under which configurations of the skeleton does a reading of
the Latin words under the arrow encipher to the Voynich inscription above it, and do as many configurations do so
on shuffled wheels and for random targets?

Readings  the table of remotefox_analyza_kola.md (Nápis latinkou u kresby dvou kol na f66r) and
          docs/studie/f66r_a_latinsky_napis.md: word 1 `jen aen alen uen clen aien`, the same with `u` at the end,
          `dan len den` (15); word 2 `muo mus mua mue` (`mvo` = `muo`, v = u: 4); word 3 `glep glef clef clep del`
          (5): 300 readings.
Targets   both readings of the last word, as the Stateful Wheel (f66r_stateful_wheel.TARGETS) groups them:
          `otcheodaiin | chty | ykeeschem` and `... | ykeischem`; Latin word i -> group i; every group is one
          Voynich word for the schedule (turn vword). Alphabet of kostra (kostra.ALPHABET: the units of the canon,
          ch -> e e, the a family one unit, t and k apart, every reading of a bench an alternative), pf and rs folded.
Superseded  main refuses to run (SUPERSEDED): the rows of kostra_p4 / kostra_p4v were run on the glyph alphabet
          and their names hold those checkpoints; kostra_inscription_subst.py (kostra_p4c) is the canonical run.
Configuration  device x turn x step x start setting x seam variant x empty x pf x rs (kostra.Skeleton; group and
          form do not apply: the unit is the Latin word, the inscription stands on f66r).
Search    key-free first: every group must split into exactly as many pieces as its Latin word has letters at the
          settings the schedule gives (kostra.parse_word, the seam undone by kostra.variants). Then the key: letter
          -> item injective, a letter keeps its item, a repeated letter writes what its item writes at the new
          setting; a silent letter (empty yes) takes an item that writes nothing there. At most NODES steps per
          search (an unfinished search is counted apart).
Nulls     the same on NULL_WHEELS shuffled wheels, and NULL_TARGETS random targets: manuscript words with the glyph
          lengths of `otcheo daiin chty ykees chem`, grouped 2 + 1 + 2.
Verdict   the manuscript's composing configurations against the nulls', per reading. When something composes on the
          manuscript and not on the nulls, the next step is to walk all 10! keys of it (not done here).
Rosetta   (f66r_stateful_wheel, the full run) covers input ring 2, cut 2/3, static and +k clicks per letter, paths
          of up to 5 moves with the emits of wheel_programs (no first1 / last1), no seam rule, every letter writing,
          and the readings `u en mue clef` / `uenmueclef` only; --skip-rosetta (default) leaves out exactly that
          overlap here, and the run prints the two lists of rules side by side.
Control   one composing configuration planted: a random reading enciphered by a random configuration of the shard
          with a random key (seam rule applied) is the target; the search must list the planted configuration.

Queue     `kostra_p4: --job NAME --ring R --cut C --family F --out O --emit E` (one device per job, everything else
          inside); rows: --write-jobs (data/kostra_p4_jobs.txt), the check row first (--check: the control only).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription.py --check > kostra_inscription_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription.py --write-jobs
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import kostra  # noqa: E402
import fingerprints as fp  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
import f66r_stateful_wheel as sw  # noqa: E402

FAMILY = "kostra_p4"
WORD1 = ("jen", "aen", "alen", "uen", "clen", "aien", "jenu", "aenu", "alenu", "uenu", "clenu", "aienu", "dan", "len", "den")
WORD2 = ("muo", "mus", "mua", "mue")
WORD3 = ("glep", "glef", "clef", "clep", "del")
TARGETS = {"ykeeschem": ("otcheodaiin", "chty", "ykeeschem"), "ykeischem": ("otcheodaiin", "chty", "ykeischem")}
NULL_WORDS = ("otcheo", "daiin", "chty", "ykees", "chem")
NULL_WHEELS = 3
NULL_TARGETS = 5
NODES = 20000
SHOW = 20
# letters a wrapper treats as unknown (any item, also one a known letter has); kostra_inscription_variants sets them
UNKNOWN = ""
DATA = Path(__file__).resolve().parent.parent / "data"
JOBS = DATA / "kostra_p4_jobs.txt"


SUPERSEDED = (
    "kostra_p4 and kostra_p4v ran on the glyph alphabet (the a family cut, sh one glyph) and their job names hold those "
    "checkpoints, so the queue would adopt them: the inscription runs in the units of the canon as kostra_p4c "
    "(kostra_inscription_subst.py); the functions here stay in use by it"
)


def main() -> None:
    raise ValueError(SUPERSEDED)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kostra.add_arguments(p)
    p.add_argument("--job", default="kostra_p4_local")
    p.add_argument("--turns", nargs="+", default=list(kostra.TURNS), choices=kostra.TURNS)
    p.add_argument("--check", action="store_true")
    p.add_argument("--with-rosetta", action="store_true", help="do not leave out what the Stateful Wheel's full run covers")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def readings() -> list[tuple[str, str, str]]:
    return list(itertools.product(WORD1, WORD2, WORD3))


def target_words(words: tuple[str, ...], fold: dict[str, str]) -> list[kostra.Word]:
    """The target words in kostra's alphabet (the units of the canon, every reading as an alternative), folded."""
    return [fp.as_word(tuple(kostra.folded(r, fold) for r in fp.piece_readings(w, alphabet=kostra.ALPHABET))) for w in words]


def null_targets(fold: dict[str, str], rng: random.Random) -> list[list[kostra.Word]]:
    """NULL_TARGETS targets of manuscript words with the unit lengths of the inscription's five words, grouped 2 + 1 + 2."""
    lengths = [len(fp.piece_readings(w, alphabet=kostra.ALPHABET)[0]) for w in NULL_WORDS]
    by_length: dict[int, list[kostra.Word]] = {}
    for page in kostra.manuscript("B", "keep", "asis", "asis") + kostra.manuscript("A", "keep", "asis", "asis"):
        for line in page.lines:
            for w in line:
                by_length.setdefault(len(w), []).append(kostra.folded(w, fold))
    out = []
    for _ in range(NULL_TARGETS):
        w = [rng.choice(by_length[n]) for n in lengths]
        out.append([w[0] + w[1], w[2], w[3] + w[4]])
    return out


def rosetta_covers(sk: kostra.Skeleton, reading: tuple[str, str, str]) -> bool:
    """The overlap with the Stateful Wheel's full run (see the module)."""
    return (
        sk.ring == 2
        and sk.cut == "23"
        and sk.seam == "none"
        and not sk.empty
        and sk.emit in kostra.COPY_EMITS
        and sk.emit not in ("first1", "last1")
        and sk.turn in ("char", "line")
        and "".join(reading) == "uenmueclef"
    )


def entries(sk: kostra.Skeleton, s0: int, lengths: list[int], n: int) -> list[int]:
    """The setting at the first letter of every group: line static, vword one step a group, char one step a letter."""
    if sk.turn == "line":
        return [s0] * len(lengths)
    if sk.turn == "vword":
        return [(s0 + g * sk.step) % n for g in range(len(lengths))]
    out, at = [], 0
    for length in lengths:
        out.append((s0 + at * sk.step) % n)
        at += length
    return out


def composes(device: kostra.Device, sk: kostra.Skeleton, s0: int, reading: tuple[str, str, str], options: list[tuple[kostra.Variant, ...]], cache: dict) -> str:
    """'yes' (a key exists), 'no', or 'open' (the search ran out of NODES)."""
    n = device.n_settings
    lengths = [len(w) for w in reading]
    starts = entries(sk, s0, lengths, n)
    step_in_word = sk.step if sk.turn == "char" else 0
    for g, (opts, entry, length) in enumerate(zip(options, starts, lengths)):
        key = (opts, entry, step_in_word, length)
        if key not in cache:
            cache[key] = any(kostra.parse_word(device, v, entry, step_in_word, length, length) for v in opts)
        if not cache[key]:
            return "no"
    return key_search(device, sk, starts, step_in_word, reading, options)


def key_search(device: kostra.Device, sk: kostra.Skeleton, starts: list[int], step_in_word: int, reading: tuple[str, str, str], options: list[tuple[kostra.Variant, ...]]) -> str:
    """
    Letters in order; every letter holds the set of items it may still be (all items at first), narrowed at every
    occurrence to the items whose piece at that setting is the next stretch of the group (or that write nothing
    there, empty yes); at the end the letters must get distinct items (a matching).
    """
    n = device.n_settings
    budget = [NODES]
    everything = frozenset(range(device.n_items))
    silent = [frozenset(x) for x in device.silent]

    def go(g: int, cores: tuple, p: int, j: int, domains: dict) -> bool | None:
        budget[0] -= 1
        if budget[0] < 0:
            return None
        if g == len(reading):
            return distinct_items(domains)
        word, variant = reading[g], cores[g]
        if j == len(word):
            if p != len(variant.core):
                return False
            return go(g + 1, cores, 0, 0, domains)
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


def distinct_items(domains: dict[str, frozenset]) -> bool:
    """Whether every letter can get its own item from its set (augmenting paths)."""
    owner: dict[int, str] = {}

    def place(letter: str, seen: set) -> bool:
        for item in domains[letter]:
            if item in seen:
                continue
            seen.add(item)
            if item not in owner or place(owner[item], seen):
                owner[item] = letter
                return True
        return False

    return all(place(letter, set()) for letter in domains)


def configurations(base: kostra.Skeleton, turns: list[str], max_steps: int):
    for turn in turns:
        for empty in (False, True):
            for pf in kostra.SENT_PF:
                for rs in kostra.SENT_RS:
                    branch = replace(base, turn=turn, empty=empty, pf=pf, rs=rs)
                    device = kostra.Device(branch)
                    if not empty and not device.always:
                        continue
                    steps = list(kostra.steps(device))[: max_steps or None]
                    for seam, mode, prob in kostra.seam_variants():
                        for k in steps:
                            yield replace(branch, step=k, seam=seam, seam_mode=mode, seam_prob=prob), device


def fits(device: kostra.Device, sk: kostra.Skeleton, reading: tuple[str, str, str]) -> bool:
    """Whether every distinct letter of the reading can get its own item (empty no: of the items writing at every setting)."""
    return len(set("".join(reading))) <= len(device.writing if sk.empty else device.always)


def count_hits(device: kostra.Device, sk: kostra.Skeleton, targets: list[list[kostra.Word]], skip_rosetta: bool) -> list[Counter]:
    """Per target: reading -> number of start settings under which it composes ('open' counted as key 'open',
    readings with more distinct letters than usable items as key 'impossible')."""
    out = []
    tables = kostra.seam_tables(sk.pf, sk.rs)
    for target in targets:
        options = [kostra.variants(target, g, sk, tables) for g in range(len(target))]
        hits: Counter = Counter()
        if not all(options):
            out.append(hits)
            continue
        cache: dict = {}
        for reading in readings():
            if skip_rosetta and rosetta_covers(sk, reading):
                continue
            if not fits(device, sk, reading):
                hits["impossible"] += 1
                continue
            for s0 in range(device.n_settings):
                result = composes(device, sk, s0, reading, options, cache)
                if result == "yes":
                    hits["/".join(reading)] += 1
                elif result == "open":
                    hits["open"] += 1
        out.append(hits)
    return out


def run(args: argparse.Namespace) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    state.setdefault("configs", {})
    base = kostra.from_args(args)
    print(f"== floor 4, inscription of f66r: device {base.device_name}; {len(readings())} readings x {len(TARGETS)} targets", flush=True)
    print_rules()
    if "control" not in state:
        p1.status(args, FAMILY, 0, 1, "configurations (controls)", time.time(), 0)
        state["control"] = controls(base, args.turns)
        p1.save(args, state, False, started_at)
    for c in state["control"]:
        if c["found"] is None:
            print(f"   control {c['planted']}: {c['why']}", flush=True)
            continue
        print(f"   control: planted {c['planted']} start {c['start']} reading {c['reading']} target {c['target']}: {'FOUND' if c['found'] else 'MISSED'}", flush=True)
    missed = sum(c["found"] is False for c in state["control"])
    print(f"   controls found {sum(bool(c['found']) for c in state['control'])}, missed {missed}, no plant {sum(c['found'] is None for c in state['control'])}", flush=True)
    if args.check:
        p1.save(args, state, True, started_at, force=True)
        return

    rng = random.Random(p1.hash_seed(base.device_name))
    nulls_of: dict = {}
    configs = list(configurations(base, args.turns, args.max_steps))
    run_started, done_here = time.time(), 0
    for sk, device in configs:
        if sk.name in state["configs"]:
            continue
        fold = kostra.fold_of(sk.pf, sk.rs)
        targets = [target_words(t, fold) for t in TARGETS.values()]
        if (sk.pf, sk.rs) not in nulls_of:
            nulls_of[sk.pf, sk.rs] = null_targets(fold, rng)
        manuscript = count_hits(device, sk, targets, not args.with_rosetta)
        record = {"manuscript": [dict(h) for h in manuscript]}
        if any(h.get("impossible") for h in manuscript):
            record["impossible"] = f"{max(h.get('impossible', 0) for h in manuscript)} readings have more distinct letters than the {len(device.writing if sk.empty else device.always)} usable items"
        if any(sum(v for r, v in h.items() if r not in ("open", "impossible")) for h in manuscript):
            wheels = [count_hits(kostra.shuffled_device(sk, seed), sk, targets, not args.with_rosetta) for seed in range(1, NULL_WHEELS + 1)]
            record["null_wheels"] = [sum(sum(v for r, v in h.items() if r not in ("open", "impossible")) for h in w) for w in wheels]
            record["null_targets"] = [sum(v for r, v in h.items() if r not in ("open", "impossible")) for h in count_hits(device, sk, nulls_of[sk.pf, sk.rs], False)]
            print(
                f"   {sk.name}: manuscript {[sum(v for r, v in h.items() if r not in ('open', 'impossible')) for h in manuscript]} composing (reading x start), nulls: wheels {record['null_wheels']}, targets {record['null_targets']}",
                flush=True,
            )
        state["configs"][sk.name] = record
        done_here += 1
        p2_status(args, len(configs), len(state["configs"]), run_started, done_here)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            sys.exit(lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)
    print_summary(state)


def p2_status(args: argparse.Namespace, total: int, done: int, run_started: float, done_here: int) -> None:
    import kostra_unwind as p2

    p2.write_status(args, total, done, run_started, done_here, FAMILY)


def print_rules() -> None:
    rosetta = [r.name for r in sw.rules_for("words")]
    print(
        f"   Stateful Wheel rules_for('words'): {len(rosetta)}: static, char+1..67 (clicks of 360/68 after every letter), word+1..67 (after every Latin word), quarter/char, quarter/word, item+-, glyph+-, length+-, letter+-",
        flush=True,
    )
    print(
        "   kostra steps: k = 0..N-1 places of the input ring (ring 2: 68 glyph places, ring 4: 59, not even), after every line (static here), every Voynich word (= group), every Latin letter; seam rules, silent letters, first1 / last1, 300 readings",
        flush=True,
    )
    print("   left out as covered by the Stateful Wheel's full run: ring 2, cut 23, turn char / line, no seam, every letter writing, emits of wheel_programs, reading uen mue clef", flush=True)


def controls(base: kostra.Skeleton, turns: list[str]) -> list[dict]:
    """One plant per branch (turn x seam variant, empty yes; see the module)."""
    return [control(base, turn, variant) for turn in turns for variant in kostra.seam_variants()]


def control(base: kostra.Skeleton, turn: str, variant: tuple[str, str, float]) -> dict:
    """A planted composing configuration of the branch must be found."""
    rng = random.Random(p1.hash_seed(base.device_name + turn + str(variant)))
    seam, mode, prob = variant
    for _ in range(50):
        branch = replace(base, turn=turn, empty=True)
        device = kostra.Device(branch)
        k = rng.choice(list(kostra.steps(device)))
        sk = replace(branch, step=k, seam=seam, seam_mode=mode, seam_prob=prob)
        possible = [r for r in readings() if fits(device, sk, r)]
        if not possible:
            return {"planted": f"{base.device_name} {turn} {variant}", "found": None, "why": f"impossible: {len(device.writing)} writing items, every reading has more distinct letters"}
        reading = rng.choice(possible)
        letters = sorted({c for c in "".join(reading) if c not in UNKNOWN})
        items = list(device.writing)
        rng.shuffle(items)
        key = dict(zip(letters, items))
        key |= {c: rng.choice(items) for c in sorted(set("".join(reading)) & set(UNKNOWN))}
        s0 = rng.randrange(device.n_settings)
        lengths = [len(w) for w in reading]
        starts = entries(sk, s0, lengths, device.n_settings)
        step_in_word = k if turn == "char" else 0
        words = []
        for word, entry in zip(reading, starts):
            glyphs = []
            for j, letter in enumerate(word):
                glyphs.extend(device.tables[(entry + j * step_in_word) % device.n_settings][key[letter]] or ())
            words.append(tuple(glyphs))
        if not all(words):
            continue
        target = kostra.apply_seam(words, sk, kostra.seam_tables(sk.pf, sk.rs), rng)
        options = [kostra.variants(target, g, sk, kostra.seam_tables(sk.pf, sk.rs)) for g in range(len(target))]
        found = composes(device, sk, s0, reading, options, {}) == "yes"
        return {"planted": sk.name, "start": s0, "reading": "/".join(reading), "target": " ".join("".join(w) for w in target), "found": found}
    return {"planted": f"{base.device_name} {turn} {variant}", "found": None, "why": "no plant writes all three words in 50 draws"}


def print_summary(state: dict) -> None:
    rows = []
    for name, r in state["configs"].items():
        book = sum(sum(v for k, v in h.items() if k not in ("open", "impossible")) for h in r["manuscript"])
        if book:
            rows.append((book, name, r))
    print(f"\n== summary: configurations {len(state['configs'])}, composing on the manuscript {len(rows)}", flush=True)
    for book, name, r in sorted(rows, reverse=True)[:SHOW]:
        readings_hit = sorted({k for h in r["manuscript"] for k in h if k not in ("open", "impossible")})
        print(f"   {name}: {book} (reading x start); null wheels {r.get('null_wheels')}, null targets {r.get('null_targets')}; readings {readings_hit[:5]}", flush=True)


def write_jobs() -> None:
    rows = []
    for variant in kostra.device_variants():
        rows.append(p1.device_row(FAMILY, variant, "", ""))
    check = f"{FAMILY}: --job {FAMILY}_check --ring 2 --cut 23 --family copy --out 4 --emit whole --check"
    JOBS.write_text(
        "# kostra_inscription.py (floor 4): the control first, then one device per job (turns, empty, steps, starts, seams, folds, 300 readings x 2 targets inside)\n"
        + "\n".join([check, *rows])
        + "\n"
    )
    print(f"{1 + len(rows)} job rows into {JOBS}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
