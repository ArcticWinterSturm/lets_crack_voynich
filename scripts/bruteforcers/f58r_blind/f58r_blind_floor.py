"""
The verdict of the blind reading of f58r.1-15 over the jobs' checkpoints (f58r_blind.py; the jobs are not changed).

Question  as f58r_blind.py: does a program of the space, set once for the paragraph, read f58r.1-15 into a period
          language above the same search on the paragraph's dealt atoms?
Measure   per program, variant and language the language's gain over the null (search.lift, bits: the
          log-likelihood ratio of the language against the pooled model on the letters read, paragraph minus null); per family, variant and language the band of
          the lifts over the family's programs (median, MAD x 1.4826) and every program's z there; a program's best
          language = its largest z (not the largest raw score: a loose model scores more on any text). The raw gain
          (paragraph minus null under the pooled model) and the line-by-line variant (the beak per line, its raw gain
          under the pooled model) beside.
Control   the plants' checkpoints (`--text plant_*`): the plant's program first in its chunk by its best language's
          gain, the language the plant's or a related one, letters back at the setting found; the negative (step +3)
          read by no program (letters back of the best < 0.15). A failed plant = "control failed", whatever the
          manuscript says.
Then      the best candidates read out: f58r.1-15 in the letters of their best language beside the words of the
          paragraph in the wheel's alphabet (the reading the path took, `e e` not `ch`, a bench with its sign); and
          f58r.16-25 under the same program and language with its settings searched anew, against NULL_DRAWS dealt
          nulls of that paragraph (z of the paragraph against them).
Verdict   holds: plants pass, a program with z >= 3 under its best language and f58r.16-25 z >= 2 under it; no: plants
          pass and no program reaches z >= 3 (for these programs and this setting per paragraph only); undecided:
          a z >= 3 the second paragraph does not confirm; control failed: a plant check failed.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/f58r_blind/f58r_blind_floor.py checkpoints/f58r_blind_w1_*.json --plants checkpoints/f58r_blind_plant_*.json > f58r_blind_w1_run.txt
"""

from __future__ import annotations

import sys
import glob
import json
import random
import argparse
from pathlib import Path

import numpy as np

from vm2 import core
from box import control
from box import sources
from box.wheel import readback
from box.plaintext import latin17
from bruteforcers.f58r_blind import space
from bruteforcers.f58r_blind import search
from bruteforcers.f58r_blind import languages
from bruteforcers.f58r_blind import paragraph
from bruteforcers.f58r_blind import f58r_blind as blind

ROMANCE = (
    "latin",
    "italian",
    "italianmed",
    "northitalian",
    "venetian",
    "lombard",
    "lombardapoc",
    "ligurianapoc",
    "piedmontese",
    "sicilian",
    "sardinian",
    "friulian",
    "romansh",
    "francoitalian",
    "occitan",
    "catalan",
    "castilian",
    "aragonese",
    "leonese",
    "navarro",
    "judeocastilian",
    "portuguese",
    "ofr",
    "frm",
)
GERMAN = ("enhg", "mhg", "mnd", "mdu")
PLANT_LANGUAGES = {"plant_latin": ROMANCE, "plant_enhg": GERMAN, "plant_negative": ()}
LETTERS_BACK = {"plant_latin": 0.4, "plant_enhg": 0.3}
NEGATIVE_LETTERS = 0.15
HOLDS_Z = 3.0
SECOND_Z = 2.0
MIN_FAMILY = 5
NULL_DRAWS = 5
MAD = 1.4826
PREDICTION = blind.PREDICTION
RULE = control.Rule(
    holds=f"z >= {HOLDS_Z}",
    checks=(),
    power=None,
    show=("lift", "gain", "z", "language", "second z"),
    prediction=PREDICTION,
    changes=blind.CHANGES,
)


def main() -> None:
    args = parse_args()
    box = control.Control("f58r_blind_floor", RULE, gains_of, seed=blind.SEED, script=__file__)
    print(box.header(sources.banner(sources.page(blind.PAGE))))
    plants_ok = plants(args.plants)
    table = Table()
    files = sorted({f for pattern in args.checkpoints for f in glob.glob(pattern)})
    registrations = set()
    for f in files:
        record = json.loads(Path(f).read_text())
        if record.get("text") != "manuscript":
            continue
        registrations.add(record["registration"])
        table.add(record)
    print(
        f"\nmanuscript: {len(files)} files, {table.size()} programs, registrations {', '.join(r[:12] for r in registrations)}"
    )
    if not table.size():
        print("verdict: undecided (no manuscript checkpoints)")
        return
    best = table.report(args.show)
    if args.read:
        read_out(best[: args.read], table.names)
    second = second_paragraph(best[: args.second], table.names) if args.second else {}
    print(verdict(plants_ok, best, second))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("checkpoints", nargs="+")
    p.add_argument("--plants", nargs="*", default=[])
    p.add_argument("--show", type=int, default=20)
    p.add_argument("--read", type=int, default=3, help="candidates read out on f58r.1-15")
    p.add_argument("--second", type=int, default=3, help="candidates checked on f58r.16-25")
    return p.parse_args()


def gains_of(entry: dict) -> np.ndarray:
    """A variant's measure under every language: the language's gain over the null (search.lift)."""
    return search.lift(entry)


class Table:
    """The gains of every program by family and variant (rows = programs, columns = languages), read file by file."""

    def __init__(self) -> None:
        self.rows: dict[tuple[str, str], list[tuple[str, np.ndarray, float]]] = {}
        self.names: list[str] = []

    def add(self, record: dict) -> None:
        self.names = record["languages"]
        for got in record["records"]:
            family = got["program"].split(":")[0]
            for variant, entry in got["variants"].items():
                line = entry["text"].get("line_pooled", np.nan) - entry["null"].get("line_pooled", np.nan)
                setting = [entry["text"]["top"][j] for j in entry["text"]["arg"]]
                self.rows.setdefault((family, variant), []).append(
                    (got["program"], gains_of(entry).astype(np.float32), line, search.gain(entry), setting)
                )

    def size(self) -> int:
        return len({name for rows in self.rows.values() for name, *_ in rows})

    def report(self, show: int) -> list[dict]:
        """Bands, z, the best language of every program; the candidates by z, best first."""
        out = []
        for (family, variant), rows in sorted(self.rows.items()):
            G = np.stack([row[1] for row in rows])
            raw = np.array([row[3] for row in rows])
            median = np.median(G, 0)
            mad = MAD * np.median(np.abs(G - median), 0)
            Z = (G - median) / np.where(mad > 0, mad, np.nan)
            if len(rows) < MIN_FAMILY:
                Z = np.full(G.shape, np.nan)
            ranked = np.where(np.isnan(Z), -np.inf, Z) if not np.isnan(Z).all() else G
            best = ranked.argmax(1)
            print(f"\n{family} / {variant}: {len(rows)} programs")
            counts = np.bincount(best, minlength=len(self.names))
            order = np.argsort(-counts)[:5]
            print(
                "  best language of the programs (count): "
                + ", ".join(f"{self.names[k]} {counts[k]}" for k in order if counts[k])
            )
            top = np.argsort(-ranked[np.arange(len(rows)), best])[:show]
            if len(rows) < MIN_FAMILY:
                print(f"  under {MIN_FAMILY} programs: no band, no z (lift only)")
            print(
                "  language band (median lift, MAD) of the 5 most chosen: "
                + "; ".join(f"{self.names[k]} {median[k]:+.1f} / {mad[k]:.1f}" for k in order)
            )
            lines = np.array([row[2] for row in rows])
            line_z = (lines - np.nanmedian(lines)) / (MAD * np.nanmedian(np.abs(lines - np.nanmedian(lines))) or np.nan)
            print(f"  {'program':16s} {'language':14s} {'lift':>8s} {'z':>6s} {'raw gain':>9s} {'z line':>7s}  what")
            for i in top:
                k = int(best[i])
                name = rows[i][0]
                print(
                    f"  {name:16s} {self.names[k]:14s} {G[i, k]:+8.1f} {Z[i, k]:6.2f} {raw[i]:+9.1f} {line_z[i]:7.2f}  {label_of(name)}"
                )
                out.append(
                    {
                        "program": name,
                        "variant": variant,
                        "family": family,
                        "language": k,
                        "lift": float(G[i, k]),
                        "z": float(Z[i, k]),
                        "n": len(rows),
                        "setting": rows[i][4][k],
                    }
                )
        return sorted(out, key=lambda c: (-np.inf if np.isnan(c["z"]) else -c["z"], -c["lift"]))


def label_of(name: str) -> str:
    return program_of(name).label


def program_of(name: str) -> space.Program:
    family, index = name.split(":")
    return next(p for p in space.programs(family) if p.index == int(index))


def plants(paths: list[str]) -> bool | None:
    """The plants' checks; None without plants (the verdict is then at most `weak`)."""
    files = sorted({f for pattern in paths for f in glob.glob(pattern)})
    if not files:
        print("\nplants: none given")
        return None
    ok = True
    for f in files:
        record = json.loads(Path(f).read_text())
        truth, names = record["truth"], record["languages"]
        kind = truth["kind"]
        print(
            f"\n{kind}: {truth['label']}, {truth['setting_text']}, {truth['text']}; lengths {truth['lengths_plant']} units against the paragraph's {truth['lengths_paragraph']}"
        )
        rows = []
        for got in record["records"]:
            e = got["variants"]["reset"]
            g = gains_of(e)
            k = int(np.argmax(g))
            own = names.index(truth["language"])
            raw = search.gain(e)
            rows.append(
                (
                    got["program"],
                    float(g[k]),
                    names[k],
                    got.get("letters_back", {}).get("reset", float("nan")),
                    float(g[own]),
                    float(raw),
                )
            )
        rows.sort(key=lambda r: -r[1])
        print(
            f"  {'rank':4s} {'program':16s} {'language':14s} {'lift':>8s} {'own lang.':>9s} {'raw gain':>9s}  letters back"
        )
        for rank, (name, lift, language, back, own, raw) in enumerate(rows, 1):
            mark = " <- plant" if name == truth["program"] else ""
            print(f"  {rank:4d} {name:16s} {language:14s} {lift:+8.1f} {own:+9.1f} {raw:+9.1f}  {back:.2f}{mark}")
        if kind == "plant_negative":
            passed = rows[0][3] < NEGATIVE_LETTERS
            print(
                f"  check: the best program reads back {rows[0][3]:.2f} < {NEGATIVE_LETTERS}: {'pass' if passed else 'FAIL'}"
            )
        else:
            rank = next(r for r, row in enumerate(rows, 1) if row[0] == truth["program"])
            name, _, language, back, _, _ = rows[rank - 1]
            passed = rank == 1 and language in PLANT_LANGUAGES[kind] and back >= LETTERS_BACK[kind]
            print(
                f"  check: rank {rank} of {len(rows)}, language {language}, letters back {back:.2f} (>= {LETTERS_BACK[kind]}): {'pass' if passed else 'FAIL'}"
            )
        ok &= passed
    return ok


def context(lines, null_seed: int) -> search.Context:
    world = readback.World.build()
    pages = {"text": paragraph.text_page(lines), "null": paragraph.null_page(lines, random.Random(null_seed))}
    return search.Context(world, languages.load(), pages)


def read_out(best: list[dict], names: list[str]) -> None:
    """
    f58r.1-15 read by the candidates at the setting of their best language (read under the pooled model, as the
    search did): per line the words in the wheel's alphabet (the reading the path took) and the letters.
    """
    lines = paragraph.words(blind.PAGE, blind.PARAGRAPH)
    ctx = context(lines, blind.NULL_SEED)
    reader = search.Reader(ctx)
    for c in best:
        program = program_of(c["program"])
        k = c["language"]
        side = reader.side(program, "text")
        bound = search.bind(program, side, c["variant"])
        lattice = bound.shape.under(*ctx.pooled)
        setting = c["setting"]
        text = bound.text(program, setting)
        got = core.decode(bound.vm, lattice, text)
        print(
            f"\n{c['program']} {c['variant']} ({program.label}), {search.describe_setting(program, setting)}, {names[k]}: lift {c['lift']:+.1f}, z {c['z']:.2f} of {c['n']}"
        )
        at = 0
        for n, line in enumerate(side.page.lines):
            words = [units_read(bound, lattice, text, got, t) for t in range(at, at + len(line))]
            letters = [
                "~" if got.letters[t] is None else "".join(latin17.LETTERS17[x] for x in got.letters[t])
                for t in range(at, at + len(line))
            ]
            print(f"  f58r.{n + 1:<3d} " + " ".join(words))
            print(f"  {'':8s} " + " ".join(f"{w:{len(u)}s}" for w, u in zip(letters, words)))
            at += len(line)


def units_read(bound: search.Bound, lattice: core.Lattice, text: core.Text, got: core.Decoded, t: int) -> str:
    """The units of word t the path read, letter by letter (`.` between the letters' pieces); `~` a slip."""
    spans = bound.shape.spans
    ty = int(spans.word_type[t])
    if got.letters[t] is None:
        return "~" + "".join(spans.canon[ty])
    table = bound.vm.table("letter", text.holes[text.line_of_word[t]])
    entries = bound.vm.tables[table]
    nch = bound.vm.nch[table]
    lo, hi = spans.span_off[ty], spans.span_off[ty + 1]
    pieces = []
    for letter, (before, _, a, b, choice) in zip(got.letters[t], got.path[t]):
        entry = entries[(before * lattice.c.nl + letter) * nch + choice]
        view, col = int(entry["view"]), int(entry["col"])
        rows = [spans.span_row[i] for i in range(lo, hi) if spans.span_a[i] == a and spans.span_b[i] == b]
        weight = lambda r: lattice.logW[lattice.view_w_off[view] + r * lattice.view_ncols[view] + col]  # noqa: E731
        key = spans.keys[max(rows, key=weight)]
        pieces.append("".join(key[1]) if key[0] != "v" else "".join(spans.canon[ty]))
    return ".".join(pieces)


def second_paragraph(best: list[dict], names: list[str]) -> dict:
    """f58r.16-25 under the candidates' program, variant and language, settings searched anew, against NULL_DRAWS nulls."""
    lines = paragraph.words(blind.PAGE, 1)
    world = readback.World.build()
    langs = languages.load()
    out = {}
    print(f"\nf58r.16-25 ({paragraph.describe(lines)}), {NULL_DRAWS} dealt nulls each")
    for c in best:
        program = program_of(c["program"])
        k = c["language"]
        values = []
        for draw in range(NULL_DRAWS + 1):
            page = (
                paragraph.text_page(lines)
                if draw == 0
                else paragraph.null_page(lines, random.Random(blind.NULL_SEED + 100 + draw))
            )
            ctx = search.Context(world, langs, {"text": page})
            reader = search.Reader(ctx)
            bound = search.bind(program, reader.side(program, "text"), c["variant"])
            values.append(search.search_side(ctx, bound, program)["lang"][k])
        null = np.array(values[1:])
        z = (values[0] - null.mean()) / (null.std(ddof=1) or np.nan)
        out[(c["program"], c["variant"])] = z
        print(
            f"  {c['program']:16s} {c['variant']:6s} {names[k]:14s} paragraph {values[0]:.1f}, nulls {null.mean():.1f} +- {null.std(ddof=1):.1f}: z {z:.2f}"
        )
    return out


def verdict(plants_ok: bool | None, best: list[dict], second: dict) -> str:
    top = best[0] if best else None
    if plants_ok is False:
        return "\nverdict: control failed (a plant check failed; the manuscript's numbers say nothing)"
    if top is None or top["z"] < HOLDS_Z:
        word = "no" if plants_ok else "weak"
        return f"\nverdict: {word} (best z {top['z']:.2f} < {HOLDS_Z}; for these programs, one setting per paragraph)"
    confirmed = [c for c in best if c["z"] >= HOLDS_Z and second.get((c["program"], c["variant"]), -np.inf) >= SECOND_Z]
    if confirmed and plants_ok:
        c = confirmed[0]
        return f"\nverdict: holds ({c['program']} {c['variant']}, z {c['z']:.2f}, second paragraph z {second[(c['program'], c['variant'])]:.2f})"
    return (
        "\nverdict: undecided (z >= 3 on f58r.1-15, not confirmed on f58r.16-25"
        + ("" if plants_ok else ", no plants")
        + ")"
    )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
