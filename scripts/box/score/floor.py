"""
The floor of a readback wave's verdict (geo_readback, geo_readback2, geo_readback3): what Timm's self-citation
reads on the wheel, held as the floor every machine must clear, and the excess of a text over its null draws.

    statistic       every machine's excess over the mean of the draws less its floor; G = the largest; the
                    leave-one-out null G of every draw; margin = G - the largest null G; rank among the draws
    anchor_floor    the floor per machine = its largest excess over its dealt wheels on Timm's seeds; every seed
                    held out against the other seeds' floor (the negative check); the Timm null G for T
    class_power     power per class = the share of its power plants whose machine's excess less its floor
                    clears the threshold
    assemble        a text's searches as whole vectors from the shards of its checkpoints
    require_sources a checkpoint read under other sources is refused (box.sources.fingerprint)

Wave 1 (geo_readback_floor) has one Timm text and whole vectors per checkpoint: gather, readable, measure_readable,
measure_unreadable, readable_top_table; its floor is Timm's margin, one point.

A wave hands its machine space as a Space (how shards map onto machines, how a machine is printed); the reports
print what the floors of waves 2 and 3 printed before they were merged here (30 Oct 2026), line for line.
"""

from __future__ import annotations

import json
import math
import base64
import numpy as np
from pathlib import Path
from dataclasses import dataclass
from collections.abc import Callable

from box import sources
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result

FAMILIES = readback.FAMILIES
UNREADABLE = "glyph"


@dataclass(frozen=True)
class Space:
    """
    A wave's machine space as the floor reads it.

    name: the space (2aq4, 3aq ...); label: how the printout names it ("" when it does not, as wave 3);
    used_size(limit): machines a run of the first `limit` batches covers; shard_machines(batches): the machine
    indices of a shard's batches; machine_at / machine_index: a machine and its index; decode(page, reader, wheel,
    machine, lm): the wave's reading of a page; null_wheel(family, page, real, k): the k-th draw of a null family;
    timm_data(found, floor): the data of a Timm row for the wave's measure; word_joiner: how the reading for the
    eyes joins a word's canonical units.
    """

    name: str
    label: str
    used_size: Callable[[int], int]
    shard_machines: Callable[[tuple[int, ...]], np.ndarray]
    machine_at: Callable[[int], object]
    machine_index: Callable[[object], int]
    decode: Callable
    null_wheel: Callable
    timm_data: Callable[[dict, object], tuple]
    word_joiner: str = ""

    def prefix(self, separator: str = " ") -> str:
        return f"{self.label}{separator}" if self.label else ""


def statistic(real: np.ndarray, nulls: np.ndarray, floor: np.ndarray | float = 0.0) -> dict[str, float]:
    """
    gr.statistic with sums instead of copies: every machine's excess over the draws' mean less its floor, G = the
    largest; the leave-one-out null G of every draw (a dealt draw carries no floor of the real wheel).
    """
    n = len(nulls)
    total = nulls.sum(0, dtype=np.float64)
    excess = real - total / n - floor
    out = {"G": float(excess.max()), "best": int(excess.argmax())}
    if n < 3:
        return out | {"null G max": math.nan, "margin": math.nan, "rank": math.nan, "null G": []}
    null_g = np.array([float((nulls[i] - (total - nulls[i]) / (n - 1)).max()) for i in range(n)])
    return out | {"null G max": float(null_g.max()), "margin": float(out["G"] - null_g.max()), "rank": int((null_g >= out["G"]).sum()) + 1, "null G": null_g.tolist()}


def floor_at(floor, k: int) -> float:
    """A machine's Timm floor; NaN for a machine outside a --limit run (its plant then counts as not seen)."""
    if np.ndim(floor) == 0:
        return float(floor)
    return float(floor[k]) if k < len(floor) else math.nan


def class_power(plants: list[dict], threshold: float, floor) -> dict[int, float]:
    """Per power class the share of its power plants whose machine's excess less its floor clears the threshold."""
    by_class: dict[int, list[float]] = {}
    for p in plants:
        by_class.setdefault(p["class"], []).append(p["excess"] - floor_at(floor, p["machine"]))
    return {c: float(np.mean(np.array(v) > threshold)) for c, v in by_class.items()}


def class_word(holds: bool | None, power: float, line: float) -> str:
    """A class's word: 'candidate' (f66r is (a)), 'no' (f66r not (a), power >= line), 'below', or '?' before a verdict."""
    if holds:
        return "candidate"
    if holds is None:
        return "?"
    return "no" if power >= line else "below"


def require_sources(path: str, found: dict | None) -> None:
    """
    Fail loud on a checkpoint read under other sources than the ones read now (box.sources.fingerprint: the
    alphabet and the reading layer): its scores belong to another reading of the page and of the plants' truth.

    Raises:
        ValueError: A checkpoint without sources (before they entered the registration) or with other ones.
    """
    current = sources.fingerprint()
    if found != current:
        raise ValueError(f"{path}: a checkpoint read under other sources ({described(found)}), not the current ones ({described(current)}): run its job again")


def described(found: dict | None) -> str:
    return "none recorded" if found is None else f"{found['alphabet']}, reading layer {found['sha256'][:12]}"


def require_finite(space: str, text: str, found: dict, floor) -> None:
    """
    Fail loud before a verdict row: every family's G and leave-one-out null G must be finite. Under P-C a machine
    that cannot write a q word on a wheel scores -inf there; a mean over such draws gives +inf or NaN excesses and
    the verdict turns into inf - inf. Reported with the space, text and family so the broken checkpoints are found.

    Raises:
        ValueError: A family's G or null G is not finite.
    """
    for family in [f for f in FAMILIES if f in found]:
        with np.errstate(invalid="ignore"):
            stats = statistic(found["real"], found[family], floor if family == "wheel" else 0.0)
        bad = {k: stats[k] for k in ("G", "null G max") if not math.isfinite(stats[k]) and not (k == "null G max" and len(found[family]) < 3)}
        if bad:
            with np.errstate(invalid="ignore"):
                excess = found["real"] - found[family].mean(0)
            raise ValueError(
                f"family {family} of {text} {space} is not finite ({', '.join(f'{k} {v}' for k, v in bad.items())}); "
                f"machines: excess +inf {int(np.isposinf(excess).sum())}, NaN {int(np.isnan(excess).sum())}, real -inf {int(np.isneginf(found['real']).sum())}, "
                f"some draw -inf {int(np.isneginf(found[family]).any(0).sum())} of {len(excess)}"
            )


def decode_array(text: str, dtype=np.float32) -> np.ndarray:
    return np.frombuffer(base64.b64decode(text), dtype=dtype).astype(np.float64)


def assemble(space: Space, text: str, by_search: dict, limit: int) -> dict | None:
    """
    One text's searches as whole vectors (real, every family's draws, the read share of the real search) from its
    shards {search: {(shard, shards, limit): path}}; None when a shard is missing.

    Raises:
        ValueError: A shard whose scores do not match its machines.
    """
    size = space.used_size(limit)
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
            machines = space.shard_machines(tuple(record["batches"]))
            values = decode_array(got["scores"])
            if len(values) != len(machines):
                raise ValueError(f"{path}: {len(values)} scores for {len(machines)} machines")
            vector[machines] = values
            if read is not None:
                read[machines] = decode_array(got["read"], np.uint8) / 255
            top += got.get("languages") or []
        if np.isnan(vector).any():
            print(f"  {space.prefix()}{text} {search}: {int(np.isnan(vector).sum())} machines missing (shards absent)")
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


def anchor_floor(box, space: Space, searches: dict, limit: int, timms) -> tuple[np.ndarray, list[float]]:
    """
    Every machine's floor = its largest excess over its dealt wheels on Timm's seeds read under the anchor (the same
    measure as the plants and f66r), the Timm null G for T; and the negative check: every seed held out against the
    floor of the other seeds (it must not clear it + 50). box: the floor's box.control.Control; searches: {text:
    {search: shards}}; timms: the names of Timm's seeds.

    Raises:
        ValueError: A Timm seed missing (the floor is the largest of the seeds, registered).
    """
    own, null_max = {}, []
    for name in timms:
        found = assemble(space, name, searches.get(name, {}), limit)
        if found is None:
            raise ValueError(f"Timm {name} of {space.name} under the anchor missing: the floor needs all of {', '.join(timms)}")
        require_finite(space.name, name, found, 0.0)
        row = box.candidate(f"{name} {space.name}", name, space.timm_data(found, 0.0))
        null_max.append(row.values["null G max wheel"])
        own[name] = (found, found["real"] - found["wheel"].mean(0))
        print(f"{space.prefix()}{name} (anchor): " + ", ".join(f"{k} {fmt(v)}" for k, v in row.values.items()))
    floor = np.max([excess for _, excess in own.values()], 0)
    for name, (found, _) in own.items():
        others = np.max([excess for other, (_, excess) in own.items() if other != name], 0)
        row = box.candidate(f"{name} held out", name, space.timm_data(found, others))
        print(f"{space.prefix()}{name} held out against the other four seeds' floor: " + ", ".join(f"{k} {fmt(row.values[k])}" for k in ("G", "excess", "above floor")))
    return floor, null_max


def feeders(head: str, floor: np.ndarray, machine_at: Callable[[int], object], n: int = 5) -> str:
    """The floor's spread and the machines Timm feeds most: `head`: median, 90 %, max; then the top n."""
    lines = [f"{head}: median {np.median(floor):+.1f}, 90 % {np.quantile(floor, 0.9):+.1f}, max {floor.max():+.1f} bits; Timm feeds most:"]
    for k in np.argsort(-floor)[:n]:
        lines.append(f"    {floor[k]:+8.1f}  {machine_at(int(k)).describe()}")
    return "\n".join(lines)


def top_table(found: dict, space: Space, truth, floor, n: int = 10) -> str:
    families = [f for f in FAMILIES if f in found and len(found[f]) >= 2]
    excess = {f: found["real"] - found[f].mean(0) - (floor if f == "wheel" else 0.0) for f in families}
    floor = np.broadcast_to(floor, found["real"].shape)
    order = list(np.argsort(-excess["wheel"])[:n])
    if truth is not None and space.machine_index(truth) < len(found["real"]) and space.machine_index(truth) not in order:
        order.append(space.machine_index(truth))
    lines = ["  excess over the mean of the draws, bits (wheel: less the machine's Timm floor, beside):", "  " + " ".join(f"{f:>8}" for f in families) + f" {'floor':>7} {'read':>5} {'log2 LR':>9}  machine"]
    for k in order:
        mark = "  <- true" if truth is not None and space.machine_at(int(k)) == truth else ""
        lines.append("  " + " ".join(f"{excess[f][k]:8.1f}" for f in families) + f" {floor[k]:7.1f} {found['read'][k]:5.2f} {found['real'][k]:9.1f}  {space.machine_at(int(k)).describe()}{mark}")
    return "\n".join(lines)


def languages_report(found: dict, space: Space) -> str:
    """The largest gain of a language over Latin among the LANG_TOP machines with the best Latin score: real against every draw."""

    def best(rows: list) -> list:
        return max(rows, key=lambda r: r[2] - r[3]) if rows else [0, "-", math.nan, math.nan]

    got = found["languages"]
    real = best(got["real"])
    lines = [f"  languages (gain of the best language over Latin, best of {readback.LANG_TOP} machines): real {real[1]} {real[2] - real[3]:+.1f} bits on {space.machine_at(real[0]).describe()}"]
    for family in [f for f in FAMILIES if f in found]:
        values = [best(rows)[2] - best(rows)[3] for search, rows in got.items() if search.startswith(family + ":")]
        if values:
            lines.append(f"    {family}: real above {sum(v < real[2] - real[3] for v in values)} of {len(values)} draws; their largest gain {max(values):+.1f}")
    return "\n".join(lines)


def structure_report(space: Space, winner: int, plant_excess: dict, threshold: float, holds: bool) -> str:
    """
    Fable's column: the winning machine's excess less its floor on the space's full plants it did not write. Above
    T + 50 on any of them, it reads structure (any text of the wheel's pieces), not f66r: (a) falls to 'candidate,
    the labels' second witness and a reading for the eyes needed'.
    """
    foreign = {name: float(vector[winner]) for name, (writer, vector) in plant_excess.items() if writer != winner and winner < len(vector)}
    reader_of_structure = any(value > threshold for value in foreign.values())
    named = space.prefix(": ")
    lines = [f"\nwinner on f66r{' ' + space.label if space.label else ''}: {space.machine_at(winner).describe()}", "  (e - F) on the full plants it did not write: " + (", ".join(f"{name} {value:+.1f}" for name, value in foreign.items()) or "none in") + f"; T + 50 = {threshold:.1f}"]
    if holds and reader_of_structure:
        lines.append(f"!! {named}(a) falls to a candidate: the winner reads structure as well (above T + 50 on a plant it did not write); the labels' second witness and a reading for the eyes are needed")
    elif holds:
        lines.append(f"!! {named}(a) a candidate reading: f66r decoded below; next the labels (the second witness)")
    else:
        lines.append(f"  {named}not (a); a reader of structure: {'yes' if reader_of_structure else 'no'}")
    return "\n".join(lines)


def reading_report(found: dict, space: Space, page: readback.Page, reader, real, floor, dealt, read_top: int, note: Callable[[object], str] = lambda machine: "") -> str:
    """
    For the eyes: the read_top machines furthest above the dealt wheels, and the best machine of every null family's
    best draw, f66r decoded line by line in their best language of the 75: sign | word = classes; note(machine)
    beside a machine (wave 2: its sieve).
    """
    wheel = found["real"] - found["wheel"].mean(0) - floor
    blocks = []
    for rank, k in enumerate(np.argsort(-wheel)[:read_top], 1):
        machine = space.machine_at(int(k))
        blocks.append(read_out(space, page, real, machine, reader, f"#{rank} excess {wheel[k]:.1f} bits{note(machine)}"))
    for family in [f for f in FAMILIES if f in found and len(found[f]) >= 3]:
        draws = found[family]
        total = draws.sum(0, dtype=np.float64)
        n = len(draws)
        g_values = [float((draws[i] - (total - draws[i]) / (n - 1)).max()) for i in range(n)]
        i = int(np.argmax(g_values))
        k = int(np.argmax(draws[i] - (total - draws[i]) / (n - 1)))
        null_page, null_wheel = space.null_wheel(family, page, real, i + 1)
        if reader.anchor and family == "wheel":
            null_wheel = dealt.draw(space.machine_at(k).batch, i + 1)
        blocks.append(read_out(space, null_page, null_wheel, space.machine_at(k), reader, f"null {family} draw {i + 1} (its G {g_values[i]:.1f})"))
    return f"\nreading of f66r {space.prefix()}for the eyes (sign | word = classes read; ? a slip):\n" + "\n".join(blocks)


def read_out(space: Space, page, wheel, machine, reader, label: str) -> str:
    model, names = reader.languages()
    values, _ = reader.run(page, wheel, machine.batch, [machine.member] * len(names), model)
    best = int(values.argmax())
    lm = readback.SimpleModel(np.log2(model.unigram[best]), np.log2(model.bigram[best]))
    decoded = space.decode(page, reader, wheel, machine, lm)
    out = [f"  {label}: {machine.describe()}; best language {names[best]} ({values.max():.1f}, Latin {values[names.index('latin')]:.1f})"]
    at = 0
    for line, row in zip(page.lines, page.line_row):
        words = []
        for word in line:
            read = decoded[at]
            shown = "?" if read is None else "".join(latin17.LETTERS17[x] for x in ((read,) if isinstance(read, int) else read))
            words.append(f"{space.word_joiner.join(readback.Page.canonical(word))}={shown}")
            at += 1
        out.append(f"    {page.row_sign[row]:>5} | " + " ".join(words))
    return "\n".join(out)


def fmt(value) -> str:
    return search_result.fmt(value)


def gather(records: list[dict]) -> dict[tuple[str, str], dict]:
    """
    Wave 1: per (unit, text) the real scores and the draws of every family; the unit is the record's hand (labels)
    or f66r.

    Raises:
        ValueError: A text without its real search.
    """
    found: dict[tuple[str, str], dict] = {}
    for record in records:
        unit = f"hand {record['hand']}" if "hand" in record else "f66r"
        slot = found.setdefault((unit, record["text"]), {})
        for search, got in record["searches"].items():
            family, _, _ = search.partition(":")
            scores = readback.decode_array(got["scores"])
            if family == "real":
                slot["real"] = scores
            else:
                slot.setdefault(family, []).append(scores)
    for name, slot in found.items():
        if "real" not in slot:
            raise ValueError(f"{name}: no real search among the checkpoints")
        for family in list(slot):
            if family != "real":
                slot[family] = np.array(slot[family])
    return found


def readable() -> np.ndarray:
    """Wave 1: the machines whose piece is not a single glyph (those read anything made of f66r's vocabulary)."""
    return np.array([m.batch.piece != UNREADABLE for m in readback.MACHINES])


def measure_readable(data, rng) -> dict[str, object]:
    """
    Wave 1's measure over the readable machines: per family the statistic, excess = the smallest margin; above
    floor = excess - max(Timm's margin, 0) - margin; for a plant its machine's rank, first in its unit, the best
    machine its own but for the unit. data = (found, truth, floor, margin, one_word_lines).
    """
    found, truth, floor, margin, one_word_lines = data
    mask = readable()
    real = found["real"][mask]
    machines = [m for m, keep in zip(readback.MACHINES, mask) if keep]
    out: dict[str, object] = {}
    margins = []
    for family in [f for f in readback.FAMILIES if f in found]:
        stats = readback.statistic(real, found[family][:, mask])
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
    wheel = real - found["wheel"][:, mask].mean(0)
    best = int(wheel.argmax())
    excess = float(min(margins))
    out |= {"G": float(wheel.max()), "excess": excess, "above floor": excess - max(floor, 0.0) - margin if not np.isnan(floor) else float("nan"), "rank": int(sum(1 for m in margins if m <= 0)) + 1, "best": machines[best].describe(), "margin share": float(excess / wheel.max()) if wheel.max() else float("nan")}
    if truth is not None:
        k = machines.index(truth)
        unit = [i for i, m in enumerate(machines) if m.batch.unit == truth.batch.unit and not equivalent_step(machines[i], truth, one_word_lines)]
        out["true rank"] = int((wheel > wheel[k]).sum()) + 1
        out["first in unit"] = int(all(wheel[i] <= wheel[k] for i in unit))
        out["same but unit"] = int(same_but_unit(machines[best], truth, one_word_lines))
    return out


WORD_CLASS = frozenset(("none", *readback.WORD_STEPS))


def equivalent_step(a: readback.Machine, b: readback.Machine, one_word_lines: bool) -> bool:
    """On texts of one word per line (labels) a step taken after every word cannot act: those steps are one class."""
    same_rest = (a.batch.unit, a.batch.shape, a.batch.piece, a.member.discs, a.member.setting, a.member.rule, a.member.direction) == (b.batch.unit, b.batch.shape, b.batch.piece, b.member.discs, b.member.setting, b.member.rule, b.member.direction)
    return one_word_lines and a != b and a.batch.step in WORD_CLASS and b.batch.step in WORD_CLASS and same_rest


def same_but_unit(a: readback.Machine, b: readback.Machine, one_word_lines: bool) -> bool:
    steps_agree = a.batch.step == b.batch.step or (one_word_lines and a.batch.step in WORD_CLASS and b.batch.step in WORD_CLASS)
    return steps_agree and (a.batch.shape, a.batch.piece, a.member) == (b.batch.shape, b.batch.piece, b.member)


def measure_unreadable(data, rng) -> dict[str, object]:
    """Wave 1, post hoc: the unreadable (glyph) machines' own excess over the dealt wheels."""
    found = data[0]
    mask = ~readable()
    wheel = found["real"][mask] - found["wheel"][:, mask].mean(0)
    stats = readback.statistic(found["real"][mask], found["wheel"][:, mask])
    machines = [m for m, keep in zip(readback.MACHINES, mask) if keep]
    return {"G": stats["G"], "excess": stats["margin"], "best": machines[int(wheel.argmax())].describe()}


def readable_top_table(found: dict, truth: readback.Machine | None, n: int = 8) -> str:
    mask = readable()
    machines = [m for m, keep in zip(readback.MACHINES, mask) if keep]
    wheel = found["real"][mask] - found["wheel"][:, mask].mean(0)
    order = np.argsort(-wheel)[:n]
    lines = ["  excess over the mean of the dealt wheels, readable machines:", f"  {'bits':>8}  machine"]
    for i in order:
        lines.append(f"  {wheel[i]:8.1f}  {machines[i].describe()}" + ("  <- true" if truth is not None and machines[i] == truth else ""))
    return "\n".join(lines)
