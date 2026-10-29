"""
The verdict of wave 3 (geo_readback3, the count step): a registration of its own over the checkpoints of
geo_readback3's jobs, which it reads under their registration and does not change (as geo_readback2_floor over
wave 2), so that a fix of this report does not invalidate the pool's checkpoints.

Rule      geo_readback3's (imported): per null family the excess of every machine over its draws' mean, G, the
          leave-one-out null G; in the wheel family every machine's excess less its floor F(m) = its largest excess
          on Timm's five seeds under the anchor; excess = the smallest margin; above floor = excess - 50; (a) needs
          the best machine's read >= 0.15. Checks as registered there: the four full plants above their dealt
          wheels, their batch the winner but for the unit (a thread for a ruler), read back >= 0.15, above their
          floor + 50; every Timm seed held out below the other four's floor + 50.
Beside    the distinction (never a check): for every full plant its machine against the same key without the count
          step (geo_readback3.counterparts) on the real wheel and 3 dealt wheels; per power class the share of
          power plants whose gap is > 50 bits ("told apart"), next to the power.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback3_floor.py checkpoints/geo_readback3b_3aq_*.json > geo_readback3b_run.txt
  (jobs geo_readback3b_* under the canon of 26 Oct; the checkpoints of geo_readback3_3aq_* were read under the
  nine readings of sh and are refused, require_sources)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback3_floor.py checkpoints/geo_readback3b_3aq_*.json checkpoints/geo_readback3c_3aq_power_*.json > geo_readback3c_run.txt
  (the power under both values of qonly beside the runs of geo_readback3b: QONLY_CHANGES; geo_readback3b's power beside)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback3_floor.py --space 3aq4 checkpoints/geo_readback3d_3aq_*.json > geo_readback3d_run.txt
  (the letter entered on ring 4, its verdict on its own: INPUT_CHANGES)
"""

from __future__ import annotations

import sys
import json
import math
import argparse
import dataclasses
import numpy as np
from box.plaintext import latin17
from box.score import search_result
from box.wheel import readback
import geo_readback2 as g2
from box.wheel import machine_spaces
import geo_readback3 as g3
from pathlib import Path
from collections import Counter

from box import control
from box import sources
from geo_readback2_floor import floor_at
from geo_readback2_floor import described
from geo_readback2_floor import require_finite
from geo_readback2_floor import require_sources
from geo_readback2_floor import twin_report

QONLY_CHANGES = """\
before the power of 3aq under qonly ran (geo_readback3 power --qonly q / piece, jobs geo_readback3c_3aq_power_qq_*
  and _qp_*: none of its plants seen), after geo_readback3b's power (a piece that is q alone written as nothing: empty
  verbose words) and RemoteFox's answer of 28 Oct ("mno, nevím. buď opíše q, nebo opíše kus"; geo_readback3's
  CHANGES). The checkpoints are told apart by kind: the runs (Timm, the full plants, f66r), the power as
  geo_readback3b ran it and the power under qonly (both values), each under one registration (they need not be one),
  the power records split by qonly. Each value of qonly gets a power table of its own with its words, told against the same T + 50
  and floors from the runs; the power without qonly stays beside without a word when a value is given. Nothing else
  changes. Bound, registered with the axis: the readers of qonly read f66r and Timm otherwise than the runs' legacy
  reader only where geo_readback2's do (the piece before, and under "q" Timm in verbose; geo_readback_qonly_probe
  section 4 on 2aq: f66r excess up to 37 bits, Timm floor up to 65), far inside f66r 3aq's distance to T + 50 (excess
  -552 bits, above floor -602)."""

INPUT_CHANGES = """\
before wave 3 with the letter entered on ring 4 ran (geo_readback3 --space 3aq4, jobs geo_readback3d_3aq_*: no text of
  input 4 read in the pool, no f66r number of input 4 seen; geo_readback3's CHANGES of 28 Oct, his words of TODO T120).
  --space 3aq4: the verdict of input 4 on its own, under a registration of its own (the box named geo_readback3_floor
  3aq4), over 3aq4's checkpoints only (any other space refused; and 3aq's verdict refuses input 4's). Beside, never a
  check (his „spíš na 2“): every full plant read by its twin with the letter on the row (geo_readback2_floor.
  twin_report), and per power class the share told apart from input 2 (geo_readback2.told_apart) next to the share
  told apart from no count step. Nothing else changes: measure, checks, T, floors and words as for 3aq."""

RULE = dataclasses.replace(g3.RULE, changes=g3.RULE.changes + "\n" + QONLY_CHANGES + "\n" + INPUT_CHANGES)


def index_files(paths: list[str]) -> tuple[dict, dict]:
    """
    The checkpoints by kind, under the current sources: searches {text: {search: {(shard, shards, limit): path}}}
    (the runs) and the power plants by qonly (None: as geo_readback3b ran); the runs, the power and the power under
    qonly each under one geo_readback3 registration (they may differ).

    Raises:
        ValueError: A checkpoint not finished or read under other sources; runs or power of more than one registration.
    """
    searches: dict = {}
    plants: dict = {}
    registrations: dict[str, dict[str, str]] = {"runs": {}, "power": {}, "power under qonly": {}}
    for path in paths:
        record = json.loads(Path(path).read_text())
        if not record.get("finished"):
            raise ValueError(f"{path}: not finished")
        if record.get("space") != g3.SPACE:
            raise ValueError(f"{path}: a checkpoint of space {record.get('space')}, not {g3.SPACE} (geo_readback3_floor --space)")
        require_sources(path, record.get("sources"))
        kind = "runs" if record.get("mode") != "power" else "power" if record.get("qonly") is None else "power under qonly"
        registrations[kind].setdefault(str(record.get("registration")), path)
        if kind != "runs":
            plants.setdefault(record.get("qonly"), []).extend(record["plants"])
            continue
        for search in record["searches"]:
            searches.setdefault(record["text"], {}).setdefault(search, {})[(record["shard"], record["shards"], record.get("limit", 0))] = path
    for kind, found in registrations.items():
        if len(found) > 1:
            raise ValueError(f"{kind} checkpoints of {len(found)} registrations: {', '.join(f'{sha[:12]} ({p})' for sha, p in found.items())}")
        print(f"geo_readback3 registration of the {kind}: {next(iter(found), 'none')}; sources {described(sources.fingerprint())}")
    return searches, plants


def assemble(text: str, by_search: dict, limit: int) -> dict | None:
    """One text's searches as whole vectors (real, every family's draws) from its shards; None when one is missing."""
    size = g3.used_size(limit)
    found: dict = {}
    draws: dict[str, list] = {}
    languages: dict[str, list] = {}
    for search, shards in by_search.items():
        vector = np.full(size, np.nan, dtype=np.float32)
        read = np.zeros(size, dtype=np.float32) if search == "real" else None
        top: list = []
        for (_, _, lim), path in shards.items():
            if lim != limit:
                continue
            record = json.loads(Path(path).read_text())
            got = record["searches"][search]
            machines = g3.shard_machines(tuple(record["batches"]))
            values = g2.decode_array(got["scores"])
            if len(values) != len(machines):
                raise ValueError(f"{path}: {len(values)} scores for {len(machines)} machines")
            vector[machines] = values
            if read is not None:
                read[machines] = g2.decode_array(got["read"], np.uint8) / 255
            top += got.get("languages") or []
        if np.isnan(vector).any():
            print(f"  {text} {search}: {int(np.isnan(vector).sum())} machines missing (shards absent)")
            return None
        family, _, draw = search.partition(":")
        if family == "real":
            found["real"], found["read"] = vector.astype(np.float64), read
        else:
            draws.setdefault(family, []).append((int(draw), vector))
        languages[search] = sorted(top, key=lambda row: -row[3])[: readback.LANG_TOP]
    if "real" not in found:
        return None
    for family, got in draws.items():
        found[family] = np.array([v for _, v in sorted(got, key=lambda x: x[0])])
    found["languages"] = languages
    return found


def merge(args: argparse.Namespace) -> None:
    """Timm's floor, the full plants (with the distinction), f66r, the power and told-apart table, the winner's structure, the eyes."""
    page = readback.Page.of_f66r()
    box = control.Control("geo_readback3_floor" + ("" if g3.SPACE == "3aq" else f" {g3.SPACE}"), RULE, g3.measure, seed=g3.SEED, script=__file__)
    searches, power_plants = index_files(args.files)
    print(box.header(sources.banner(*page.provenance) + f"\nwave 3 checkpoints: {len(args.files)} files, the runs and the power each under one geo_readback3 registration; {len(g3.space_batches())} batches, {g3.space_size()} machines; floor margin {g3.MARGIN} bits; limit {args.limit or 'none'}"))
    print(g2.MEANING + "\n")
    world = readback.World.build()
    reader = g3.Reader3(world, args.tol, anchor=True)
    real = g3.Wheel3(world.real)
    dealt = g3.DealtWheels(real)
    floor, null_max = anchor_floor(box, searches, args.limit)
    plant_excess = {}
    for name, machine in g3.PLANTS.items():
        found = assemble(name, searches.get(name, {}), args.limit)
        if found is None:
            continue
        require_finite(g3.SPACE, name, found, floor)
        text, truth = g3.make_text(name, page, world)
        back = latin17.letters_back(g3.decode(text, reader, real, machine), truth.plain)
        apart = g3.distinction(reader, text, real, dealt, machine)
        row = box.candidate(name, name, (found, machine, floor, back, apart["gap"]))
        null_max.append(row.values["null G max wheel"])
        plant_excess[name] = (g3.machine_index(machine), found["real"] - found["wheel"].mean(0) - floor)
        print(f"\n{name} (true machine: {machine.describe()}): " + ", ".join(f"{k} {search_result.fmt(v)}" for k, v in row.values.items()))
        print("  distinction (excess over 3 dealt wheels, bits): " + ", ".join(f"{k} {v:+.1f}" for k, v in apart.items()))
        if machine.batch.input == 4:
            print(twin_report(reader, text, real, dealt, machine))
        print(top_table(found, machine, floor))
    found = assemble("manuscript", searches.get("manuscript", {}), args.limit)
    holds, winner = None, None
    if found is not None:
        require_finite(g3.SPACE, "manuscript", found, floor)
        row = box.manuscript(f"f66r {g3.SPACE}", (found, None, floor, None, math.nan))
        null_max += [row.values[f"null G max {f}"] for f in g3.FAMILIES if f"null G max {f}" in row.values]
        holds = row.values["candidate"] >= 1
        winner = int(np.argmax(found["real"] - found["wheel"].mean(0) - floor))
        print(f"\nf66r {g3.SPACE}: " + ", ".join(f"{k} {search_result.fmt(v)}" for k, v in row.values.items()))
        print(top_table(found, None, floor))
        print(languages_report(found))
    threshold = (max(null_max) if null_max else math.nan) + g3.MARGIN
    values = [qonly for qonly in g2.QONLY if qonly in power_plants]
    if values and power_plants.get(None):
        print("\npower beside (a piece that is q alone written as nothing, as geo_readback3b ran; no word):")
        print(power_report(power_plants[None], threshold, None, floor))
    for qonly in values or [None]:
        if values:
            print(f"\npower under qonly {qonly} (QONLY_CHANGES): a piece that is q alone written {'as q' if qonly == 'q' else 'as the piece one glyph further on'}, read under that value")
        print(power_report(power_plants.get(qonly, []), threshold, holds, floor))
    if winner is not None:
        print(structure_report(winner, plant_excess, threshold, holds))
        winner_machine = g3.machine_at(winner)
        if isinstance(winner_machine.batch, g3.Batch3):
            apart = g3.distinction(reader, page, real, dealt, winner_machine)
            print("  the winner on f66r against its key without the count step (3 dealt wheels): " + ", ".join(f"{k} {v:+.1f}" for k, v in apart.items()))
        print(reading_report(found, page, reader, real, floor, dealt))
    print(box.report())


def anchor_floor(box: control.Control, searches: dict, limit: int) -> tuple[np.ndarray, list[float]]:
    """
    Every machine's floor = its largest excess over its dealt wheels on Timm's five seeds under the anchor, the Timm
    null G for T, and the negative check: every seed held out against the other four's floor.

    Raises:
        ValueError: A Timm seed missing (the floor is the largest of the five, registered).
    """
    own, null_max = {}, []
    for name in g3.TIMMS:
        found = assemble(name, searches.get(name, {}), limit)
        if found is None:
            raise ValueError(f"Timm {name} missing: the floor needs all of {', '.join(g3.TIMMS)}")
        require_finite(g3.SPACE, name, found, 0.0)
        row = box.candidate(f"{name} {g3.SPACE}", name, (found, None, 0.0, None, math.nan))
        null_max.append(row.values["null G max wheel"])
        own[name] = (found, found["real"] - found["wheel"].mean(0))
        print(f"{name} (anchor): " + ", ".join(f"{k} {search_result.fmt(v)}" for k, v in row.values.items()))
    floor = np.max([excess for _, excess in own.values()], 0)
    for name, (found, _) in own.items():
        others = np.max([excess for other, (_, excess) in own.items() if other != name], 0)
        row = box.candidate(f"{name} held out", name, (found, None, others, None, math.nan))
        print(f"{name} held out against the other four seeds' floor: " + ", ".join(f"{k} {search_result.fmt(row.values[k])}" for k in ("G", "excess", "above floor")))
    print(f"floor per machine (Timm under the anchor): median {np.median(floor):+.1f}, 90 % {np.quantile(floor, 0.9):+.1f}, max {floor.max():+.1f} bits; Timm feeds most:")
    for k in np.argsort(-floor)[:5]:
        print(f"    {floor[k]:+8.1f}  {g3.machine_at(int(k)).describe()}")
    return floor, null_max


def top_table(found: dict, truth: machine_spaces.Machine | None, floor, n: int = 10) -> str:
    families = [f for f in g3.FAMILIES if f in found and len(found[f]) >= 2]
    excess = {f: found["real"] - found[f].mean(0) - (floor if f == "wheel" else 0.0) for f in families}
    floor = np.broadcast_to(floor, found["real"].shape)
    order = list(np.argsort(-excess["wheel"])[:n])
    if truth is not None and g3.machine_index(truth) < len(found["real"]) and g3.machine_index(truth) not in order:
        order.append(g3.machine_index(truth))
    lines = ["  excess over the mean of the draws, bits (wheel: less the machine's Timm floor, beside):", "  " + " ".join(f"{f:>8}" for f in families) + f" {'floor':>7} {'read':>5} {'log2 LR':>9}  machine"]
    for k in order:
        mark = "  <- true" if truth is not None and g3.machine_at(int(k)) == truth else ""
        lines.append("  " + " ".join(f"{excess[f][k]:8.1f}" for f in families) + f" {floor[k]:7.1f} {found['read'][k]:5.2f} {found['real'][k]:9.1f}  {g3.machine_at(int(k)).describe()}{mark}")
    return "\n".join(lines)


def languages_report(found: dict) -> str:
    def best(rows: list) -> list:
        return max(rows, key=lambda r: r[2] - r[3]) if rows else [0, "-", math.nan, math.nan]

    got = found["languages"]
    real = best(got["real"])
    lines = [f"  languages (gain of the best language over Latin, best of {readback.LANG_TOP} machines): real {real[1]} {real[2] - real[3]:+.1f} bits on {g3.machine_at(real[0]).describe()}"]
    for family in [f for f in g3.FAMILIES if f in found]:
        values = [best(rows)[2] - best(rows)[3] for search, rows in got.items() if search.startswith(family + ":")]
        if values:
            lines.append(f"    {family}: real above {sum(v < real[2] - real[3] for v in values)} of {len(values)} draws; their largest gain {max(values):+.1f}")
    return "\n".join(lines)


def power_report(plants: list[dict], threshold: float, holds: bool | None, floor) -> str:
    """
    Power per class = the share of its plants above T + 50 after the floor; told apart = the share whose gap to the
    key without the count step is > 50 bits. Rows: geometry x output x unit; columns: step x count source x nr.
    """
    if not plants:
        return "\npower: no power checkpoints"
    classes = g3.power_classes()
    by_class: dict[int, list] = {}
    for p in plants:
        by_class.setdefault(p["class"], []).append(p)
    power_of = {c: float(np.mean([p["excess"] - floor_at(floor, p["machine"]) > threshold for p in got])) for c, got in by_class.items()}
    apart_of = {c: float(np.mean([p["distinction"]["gap"] > g3.MARGIN for p in got])) for c, got in by_class.items()}
    rows = list(dict.fromkeys(c[:4] for c in classes))
    columns = list(dict.fromkeys(c[4:] for c in classes))
    lines = [f"\nPOWER {g3.SPACE}: {len(plants)} power plants over {len(by_class)} of {len(classes)} classes; T + {g3.MARGIN:.0f} = {threshold:.1f} bits; a cell = power / told apart"]
    lines.append("  " + f"{'geometry out unit':28}" + " ".join(f"{(s + ':' + src[:2] + ('' if not nr else f'{nr:+d}'))[:13]:>13}" for s, _, src, nr in columns))
    words = Counter()
    for key in rows:
        cells = []
        for column in columns:
            c = classes.index(key + column) if key + column in classes else None
            if c is None or c not in power_of:
                cells.append(f"{'-':>13}")
                continue
            word = "candidate" if holds else "no" if holds is not None and power_of[c] >= g3.POWER_LINE else "below" if holds is not None else "?"
            words[word] += 1
            cells.append(f"{power_of[c]:5.1f}{'*' if word == 'no' else ' '}/{apart_of[c]:4.1f}  ")
        geometry, r1beak, output, unit = key
        lines.append("  " + f"{geometry + ('' if r1beak == 308 else f'/{r1beak}') + ' ' + output + ' ' + unit:28}" + " ".join(cells))
    lines.append(f"  * = 'no' (f66r not (a), power >= {g3.POWER_LINE}); classes: " + ", ".join(f"{w} {n}" for w, n in words.items()))
    lines.append("  told apart < 0.8 = the count step there is not told from the same key without it (step none, the word steps, the count without the turn): the axis is indistinguishable in that class, a statement of power")
    by_click = Counter()
    hits = Counter()
    for p in plants:
        batch = g3.machine_at(p["machine"]).batch
        by_click[(batch.click, batch.shape, batch.piece)] += 1
        hits[(batch.click, batch.shape, batch.piece)] += p["excess"] - floor_at(floor, p["machine"]) > threshold
    lines.append("  by click x shape x piece (drawn per plant): " + ", ".join(f"x{k} {s} {pc} {hits[(k, s, pc)] / n:.2f} of {n}" for (k, s, pc), n in sorted(by_click.items())))
    entered = [p for p in plants if "input 2" in p]
    if entered:
        told = {c: float(np.mean([g2.told_apart(p["input 2"]) for p in got])) for c, got in by_class.items() if all("input 2" in p for p in got)}
        weak = [g3.power_classes()[c] for c, v in sorted(told.items()) if v < g3.POWER_LINE]
        lines.append(f"  told apart from input 2 (the letter on the row; gap > {g3.MARGIN:.0f} bits or input 2 cannot pick qokar): {sum(v >= g3.POWER_LINE for v in told.values())} of {len(told)} classes >= {g3.POWER_LINE}, plants {sum(g2.told_apart(p['input 2']) for p in entered)} of {len(entered)}; below {g3.POWER_LINE}: " + ("; ".join(" ".join(str(x) for x in c) for c in weak) or "none"))
    lines.append(f"  read back median {np.median([p['read back'] for p in plants]):.2f}; gap to no step median {np.median([p['distinction']['gap'] for p in plants]):+.1f} bits; seconds a plant median {np.median([p['seconds'] for p in plants]):.0f}")
    return "\n".join(lines)


def structure_report(winner: int, plant_excess: dict, threshold: float, holds: bool) -> str:
    """Fable's column (geo_readback2_floor.structure_report): the winner's excess less its floor on the full plants it did not write."""
    foreign = {name: float(vector[winner]) for name, (writer, vector) in plant_excess.items() if writer != winner and winner < len(vector)}
    structure = any(value > threshold for value in foreign.values())
    lines = [f"\nwinner on f66r: {g3.machine_at(winner).describe()}", "  (e - F) on the full plants it did not write: " + (", ".join(f"{name} {value:+.1f}" for name, value in foreign.items()) or "none in") + f"; T + 50 = {threshold:.1f}"]
    if holds and structure:
        lines.append("!! (a) falls to a candidate: the winner reads structure as well; the labels' second witness and a reading for the eyes are needed")
    elif holds:
        lines.append("!! (a) a candidate reading: f66r decoded below; next the labels (the second witness)")
    else:
        lines.append(f"  not (a); a reader of structure: {'yes' if structure else 'no'}")
    return "\n".join(lines)


def reading_report(found: dict, page: readback.Page, reader: g3.Reader3, real: g3.Wheel3, floor, dealt: g3.DealtWheels) -> str:
    """For the eyes: the READ_TOP machines furthest above the dealt wheels and the best machine of every null family's best draw, f66r decoded line by line."""
    wheel = found["real"] - found["wheel"].mean(0) - floor
    blocks = [read_out(page, real, g3.machine_at(int(k)), reader, f"#{rank} excess {wheel[k]:.1f} bits") for rank, k in enumerate(np.argsort(-wheel)[: g2.READ_TOP], 1)]
    for family in [f for f in g3.FAMILIES if f in found and len(found[f]) >= 3]:
        draws = found[family]
        total = draws.sum(0, dtype=np.float64)
        n = len(draws)
        g_values = [float((draws[i] - (total - draws[i]) / (n - 1)).max()) for i in range(n)]
        i = int(np.argmax(g_values))
        k = int(np.argmax(draws[i] - (total - draws[i]) / (n - 1)))
        null_page, wheel_k = g3.null_wheel(family, page, real, i + 1)
        if family == "wheel":
            wheel_k = dealt.draw(g3.machine_at(k).batch, i + 1)
        blocks.append(read_out(null_page, wheel_k, g3.machine_at(k), reader, f"null {family} draw {i + 1} (its G {g_values[i]:.1f})"))
    return "\nreading of f66r for the eyes (sign | word = classes read; ? a slip):\n" + "\n".join(blocks)


def read_out(page, wheel: g3.Wheel3, machine: machine_spaces.Machine, reader: g3.Reader3, label: str) -> str:
    model, names = reader.languages()
    values, _ = reader.run(page, wheel, machine.batch, [machine.member] * len(names), model)
    best = int(values.argmax())
    lm = readback.SimpleModel(np.log2(model.unigram[best]), np.log2(model.bigram[best]))
    decoded = g3.decode(page, reader, wheel, machine, lm)
    out = [f"  {label}: {machine.describe()}; best language {names[best]} ({values.max():.1f}, Latin {values[names.index('latin')]:.1f})"]
    at = 0
    for line, row in zip(page.lines, page.line_row):
        words = []
        for word in line:
            read = decoded[at]
            shown = "?" if read is None else "".join(latin17.LETTERS17[x] for x in ((read,) if isinstance(read, int) else read))
            words.append(f"{'.'.join(readback.Page.canonical(word))}={shown}")
            at += 1
        out.append(f"    {page.row_sign[row]:>5} | " + " ".join(words))
    return "\n".join(out)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("files", nargs="+", help="the checkpoints of geo_readback3's jobs")
    p.add_argument("--space", choices=tuple(g3.SPACES3), default="3aq", help="the verdict: 3aq (the letter on the row) or 3aq4 (on ring 4, its own registration)")
    p.add_argument("--limit", type=int, default=0, help="the first LIMIT batches only, as the jobs ran (0: all)")
    p.add_argument("--tol", type=float, default=search_result.TOL)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    g3.enter(args.space)
    merge(args)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
