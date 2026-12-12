"""
The cells of the syllable reader (syll_common): planted texts first (the gate of the measure), the manuscript only
by the registration. A cell is a stretch read by a view under one seed; its parts are the text and the draws of
its nulls, five draws a part.

Question  Does the reader of a view find a language planted by the view's own rule on the shape of a stretch, and
          only then: does it read the manuscript?
Measure   syll_common.judged: C, E3, E5 and G of the held-out pages read with the key searched on the learning
          pages; for a plant also the share of the held-out words read as the syllable written there, and the score
          of the found key against the planted key on the learning part (found below planted: the SEARCH did not
          find it; found above planted with few syllables back: the TEXT does not hold the key).
Null      syll_common.NULLS of the form, DRAWS draws each, every draw searched anew.
Control   the plant of the same view on the same stretch; a view whose plant is not READ under both seeds on a
          hand is undecided there and is not run on the manuscript. A plant is READ when its four measures stand
          above every draw of every null AND at least BACK of the held-out words the key reads are read as the
          syllable written there: the first alone also holds for plants the reader gives nothing back of (a
          search finds something in any text with an order and nothing in a shuffled one).
Merged    what syll_common says.

Run from data/ (X = the path of syll_capacity.py with $W/2026-12-08_hledani and $W/2026-12-08_stav added):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_run.py run --stage probe --only "hand 2 |"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_run.py summary
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import dataclasses
from pathlib import Path
from dataclasses import dataclass
from collections.abc import Callable

import numpy as np

import syll_text
import syll_i386
import pair_common as pair
import syll_common as syll
import anchor_common as anchor
from box.control import streams
from box.plaintext import folded17

REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "data" / "results" / "2026-12-09_syllable_reader"
CHUNK = 5
BACK = 0.75
SEEDS = (1, 2)
STRETCHES = ("hand 2", "hand 3", "hand 2 all", "hand 3 all")
LATIN_SLATE = "abcdefgilmnoprstu"


@dataclass(frozen=True)
class Cell:
    """A stretch read by a view under a seed: the manuscript, or the plant of the view on its shape."""

    stretch: str
    view: syll.View
    kind: str
    seed: int

    @property
    def name(self) -> str:
        return f"{self.stretch} | {self.view} | {self.kind} | seed {self.seed}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("run", "cells", "summary", "profiles"))
    parser.add_argument("--stage", choices=("probe", "gate"), default="probe")
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--file", default="plant.jsonl")
    args = parser.parse_args()
    if args.what == "cells":
        for cell in plant_cells():
            print(cell.name)
    elif args.what == "run":
        run([cell for cell in cells_of(OUT / args.file) if args.only in cell.name], OUT / args.file, args.stage)
    elif args.what == "profiles":
        profiles()
    else:
        summary(OUT / args.file)


def views() -> list[syll.View]:
    """The views of the probe (module of syll_common, View)."""
    out = []
    for model in ("pairs", "letters"):
        for share in (0.9, 0.99):
            out += [syll.View("K", model=model, share=share, top=top) for top in (128, 256, 0)]
            out.append(syll.View("S", model=model, share=share))
    out += [syll.View("K", "italian", top=top) for top in (128, 0)] + [syll.View("S", "italian")]
    out += [syll.View("K", across=False, top=top) for top in (128, 0)] + [syll.View("S", across=False)]
    return out


I386_VIEW = syll.View("K", across=False, clean="")
I386_STRETCHES = ("syll60@4000", "syll200@4000", "syll60@40000", "syll200@40000")


def i386_cells() -> list[Cell]:
    """The texts of I386 at its own length (4 000 places) and ten times that, both seeds."""
    return [Cell(name, I386_VIEW, "i386", seed) for seed in SEEDS for name in I386_STRETCHES]


FOREIGN = {"two letters": pair.Axis("A", "stem", "12"), "anchor letter": pair.Axis("K", rule="tall")}
CROSS_STRETCHES = ("hand 2 all", "hand 3 all")
CROSS_VIEWS = (syll.View("K", share=0.9, top=128), syll.View("S", share=0.9))


def cross_cells() -> list[Cell]:
    """
    The cross check: `in <writer>` a plant of a reader of one or two letters per word (I430 family A: the stem a
    letter and the edit a letter; I422: one letter by the anchor of the stem) read by a syllable view;
    `out <reader>` the syllable plant of a view read by that reader. Neither may be read.
    """
    kinds = [f"{way} {name}" for way in ("in", "out") for name in FOREIGN]
    return [Cell(name, view, kind, SEEDS[0]) for name in CROSS_STRETCHES for view in CROSS_VIEWS for kind in kinds]


GATE_VIEWS = (
    syll.View("K", share=0.9, top=128),
    syll.View("K", share=0.99, top=128),
    syll.View("K", share=0.9, top=256),
    syll.View("K", across=False, top=128),
    syll.View("K", share=0.9, top=128, clean=""),
)


def gate_cells() -> list[Cell]:
    """
    The gate: views whose plant stood on the draws of the probe and gave back what was written (the small
    catalogues: 128 words into the syllables that cover 0.9 or 0.99, 256 words, syllables cut word by word, and the
    first of them on the text as it is), on the whole hands; both seeds, every null.
    """
    return [Cell(name, view, "plant", seed) for seed in SEEDS for name in CROSS_STRETCHES for view in GATE_VIEWS]


def i386_gate_cells() -> list[Cell]:
    """The texts of I386 at 40 000 places again with RESTARTS starts and the null that is one (`units`)."""
    return [Cell(name, I386_VIEW, "i386 units", seed) for seed in SEEDS for name in I386_STRETCHES[2:]]


def structured_cells() -> list[Cell]:
    """The structured views probed again with RESTARTS starts (the first probe read one of them once)."""
    views = [syll.View("S", share=share) for share in (0.9, 0.99)]
    return [Cell(name, view, "plant", SEEDS[0]) for name in STRETCHES for view in views]


def plant_cells() -> list[Cell]:
    cells = [Cell(name, view, "plant", seed) for seed in SEEDS for name in STRETCHES for view in views()]
    short = [syll.View("K", share=0.9, top=128), syll.View("K"), syll.View("S"), syll.View("S", share=0.9)]
    return cells + [Cell("f57r+f88v>f66r", view, "plant", seed) for seed in SEEDS for view in short]


def cells_of(path: Path) -> list[Cell]:
    """The cells of a result file: the plants of the module (plant.jsonl); any other file has the cells its rows name."""
    if path.name == "plant.jsonl":
        return plant_cells()
    if path.name == "i386.jsonl":
        return i386_cells()
    if path.name == "cross.jsonl":
        return cross_cells()
    if path.name == "gate.jsonl":
        return gate_cells()
    if path.name == "i386_gate.jsonl":
        return i386_gate_cells()
    if path.name == "structured.jsonl":
        return structured_cells()
    return [cell_of(parts["text"]["fields"]) for parts in stored(path).values() if "text" in parts]


def parts_of(cell: Cell, stage: str) -> tuple[str, ...]:
    """The parts of a cell: `text`, and `<null>:<first draw>` for every CHUNK draws; the probe is the text and five draws of `line` of the first seed."""
    if stage == "probe" and cell.kind == "plant":
        return ("text", "line:0") if cell.seed == SEEDS[0] else ()
    return (
        "text",
        *(f"{kind}:{first}" for kind in nulls_for(cell.kind, cell.view.form) for first in range(0, syll.DRAWS, CHUNK)),
    )


def nulls_for(kind: str, form: str) -> tuple[str, ...]:
    """The nulls of a cell: those of the form; of I386 its own; a cross check only `line`."""
    if kind == "i386":
        return syll_i386.NULLS
    if kind == "i386 units":
        return ("units",)
    return ("line",) if kind.startswith(("in ", "out ")) else syll.NULLS[form]


def run(cells: list[Cell], path: Path, stage: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    have = stored(path)
    for cell in cells:
        for part in parts_of(cell, stage):
            if part in have.get(cell.name, {}):
                continue

            started = time.time()
            row = part_row(cell, part)
            row["seconds"] = round(time.time() - started)
            with path.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(line_of(row), flush=True)


def part_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """One part of a cell as a row of the result file (module)."""
    if cell.kind.startswith("i386"):
        return i386_row(cell, part, tick)
    if cell.kind.startswith(("in ", "out ")):
        return cross_row(cell, part, tick)

    shape = syll_text.manuscript(cell.stretch, cell.view.clean)
    plant = syll.planted(shape, cell.view, cell.seed) if cell.kind == "plant" else None
    text = plant.text if plant else shape
    learned = syll.models(cell.view)[1]
    row: dict = {"cell": cell.name, "part": part, "fields": fields_of(cell)}
    if part == "text":
        found = syll.read(syll.columns(text, cell.view), cell.view, streams.np_rng(syll.SEED, "search", cell.name))
        judged = syll.judged(found, learned)
        row |= measures(found, judged) | {"latin": judged.latin[:600], "profile": syll.profile(text, shape)}
        row |= search_fields(found)
        if plant:
            row |= planted_fields(plant, found, text, cell.view)
        if tick:
            tick()
        return row

    kind, first = part.split(":")
    draws = []
    for draw in range(int(first), int(first) + CHUNK):
        null = syll.null_text(text, kind, streams.np_rng(syll.SEED, "null", cell.name, kind, draw))
        rng = streams.np_rng(syll.SEED, "search", cell.name, kind, draw)
        found = syll.read(syll.columns(null, cell.view), cell.view, rng)
        draws.append(measures(found, syll.judged(found, learned)))
        if tick:
            tick()
    return row | {"draws": draws}


def i386_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """A part of a text of I386 (syll_i386): the stretch is `<name>@<places>`."""
    name, places = cell.stretch.split("@")
    text = syll_i386.coded(name, int(places))
    learned = syll_i386.model(int(name.removeprefix("syll")))
    row: dict = {"cell": cell.name, "part": part, "fields": fields_of(cell)}
    if part == "text":
        found = syll_i386.read(text, streams.np_rng(syll.SEED, "search", cell.name))
        judged = syll.judged(found, learned)
        row |= measures(found, judged) | {"latin": judged.latin[:600]} | search_fields(found)
        row |= {
            "back": round(syll_i386.units_back(found, text), 4),
            "planted_bits": round(syll_i386.planted_score(text) / max(1, found.learned), 4),
            "units": len(text.symbols),
            "kinds": len(set(text.symbols.tolist())),
        }
        if tick:
            tick()
        return row

    kind, first = part.split(":")
    draws = []
    for draw in range(int(first), int(first) + CHUNK):
        null = syll_i386.null_text(text, kind, streams.np_rng(syll.SEED, "null", cell.name, kind, draw))
        found = syll_i386.read(null, streams.np_rng(syll.SEED, "search", cell.name, kind, draw))
        draws.append(measures(found, syll.judged(found, learned)))
        if tick:
            tick()
    return row | {"draws": draws}


def cross_row(cell: Cell, part: str, tick: Callable[[], None] | None = None) -> dict:
    """
    A part of a cross check (cross_cells). `in`: the measures of the syllable view on the foreign plant. `out`: the
    foreign reader on the syllable plant gives C and E only; they stand in the row as c and e3, and again as gain
    and e5, so that the rule of the cell is "C and E above every draw".
    """
    way, name = cell.kind.split(" ", 1)
    foreign = FOREIGN[name]
    shape = syll_text.manuscript(cell.stretch, cell.view.clean)
    if way == "in":
        text = pair.planted(shape, foreign, cell.view.language, 0.0, cell.seed).text
    else:
        text = syll.planted(shape, cell.view, cell.seed).text

    def measured(found_text, rng) -> dict:
        if way == "in":
            found = syll.read(syll.columns(found_text, cell.view), cell.view, rng)
            return measures(found, syll.judged(found, syll.models(cell.view)[1]))
        letters = folded17.trained(cell.view.language, folded17.held_out_text(cell.view.language))
        found = pair.read(pair.halved(found_text, foreign.split), foreign, letters, rng)
        judged = anchor.judged(found)
        both = {"c": round(judged.c, 4), "e3": round(judged.e, 4), "e5": round(judged.e, 4), "gain": round(judged.c, 4)}
        return both | {"unread": round(found.unread, 4), "letters": judged.letters}

    row: dict = {"cell": cell.name, "part": part, "fields": fields_of(cell)}
    if part == "text":
        row |= measured(text, streams.np_rng(syll.SEED, "search", cell.name))
        if tick:
            tick()
        return row

    kind, first = part.split(":")
    draws = []
    for draw in range(int(first), int(first) + CHUNK):
        null = syll.null_text(text, kind, streams.np_rng(syll.SEED, "null", cell.name, kind, draw))
        draws.append(measured(null, streams.np_rng(syll.SEED, "search", cell.name, kind, draw)))
        if tick:
            tick()
    return row | {"draws": draws}


def search_fields(found: syll.Read) -> dict:
    return {
        "learned": found.learned,
        "symbols": found.symbols,
        "found_bits": round(found.score / max(1, found.learned), 4),
    }


def measures(found: syll.Read, judged: syll.Judged) -> dict:
    values = {key: round(float(getattr(judged, key)), 4) for key in syll.MEASURES}
    return values | {"unread": round(found.unread, 4), "letters": judged.letters}


def planted_fields(plant: syll.Plant, found: syll.Read, text, view: syll.View) -> dict:
    planted_bits = syll.planted_score(syll.columns(text, view), plant.truth, view) / max(1, found.learned)
    return {
        "back": round(syll.syllables_back(found, plant.truth, view), 4),
        "planted_bits": round(planted_bits, 4),
        "skipped": round(plant.skipped, 4),
        "new": round(plant.new, 4),
        "kinds": plant.kinds,
        "letters_per_word": round(float(np.mean([len(syllable) for syllable in plant.truth])), 3),
    }


def fields_of(cell: Cell) -> dict:
    return {"stretch": cell.stretch, "view": dataclasses.asdict(cell.view), "kind": cell.kind, "seed": cell.seed}


def cell_of(fields: dict) -> Cell:
    return Cell(fields["stretch"], syll.View(**fields["view"]), fields["kind"], fields["seed"])


def stored(path: Path) -> dict[str, dict[str, dict]]:
    """The rows of a result file: cell -> part -> row."""
    have: dict[str, dict[str, dict]] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            have.setdefault(row["cell"], {})[row["part"]] = row
    return have


def nulls_of(parts: dict[str, dict]) -> dict[str, list[dict]]:
    """The draws of every null a cell has, in the order of the draws."""
    out: dict[str, list[dict]] = {}
    for part in sorted((p for p in parts if p != "text"), key=lambda p: (p.split(":")[0], int(p.split(":")[1]))):
        out.setdefault(part.split(":")[0], []).extend(parts[part]["draws"])
    return out


def verdict_of(parts: dict[str, dict]) -> dict:
    """
    Per measure the lowest number of draws under the text over the nulls the cell has; `read` when every measure
    stands above every draw of every null of the form (all DRAWS of each), `probe` when above the draws there are.
    """
    text = parts["text"]
    kinds = nulls_for(text["fields"]["kind"], text["fields"]["view"]["form"])
    nulls = nulls_of(parts)
    under = {
        key: min((sum(text[key] > draw[key] for draw in draws) for draws in nulls.values()), default=0)
        for key in syll.MEASURES
    }
    fewest = min((len(draws) for draws in nulls.values()), default=0)
    above_all = bool(nulls) and all(
        all(text[key] > draw[key] for draw in draws) for draws in nulls.values() for key in syll.MEASURES
    )
    complete = set(nulls) == set(kinds) and fewest == syll.DRAWS
    back = text["back"] / max(1e-9, 1.0 - text["unread"]) if "back" in text else None
    given_back = back is None or back >= BACK
    return {
        "under": under,
        "draws": fewest,
        "back_of_read": back,
        "probe": above_all and given_back,
        "read": above_all and complete and given_back,
    }


def line_of(row: dict) -> str:
    if row["part"] != "text":
        shown = " ".join(f"{key} {max(draw[key] for draw in row['draws']):.3f}" for key in syll.MEASURES)
        return f"{row['cell']} | {row['part']} | highest draw: {shown} | {row['seconds']} s"
    shown = " ".join(f"{key} {row[key]:.3f}" for key in syll.MEASURES)
    plant = f" | back {row['back']:.3f} found {row['found_bits']:.3f} planted {row['planted_bits']:.3f}" * (
        "back" in row
    )
    return f"{row['cell']} | text | {shown} | unread {row['unread']:.3f}{plant} | {row['seconds']} s"


def summary(path: Path) -> None:
    """A line per cell: the measures, how many draws stand under each, what the plant gave back and why not."""
    have = stored(path)
    print(f"{path.name}: {len(have)} cells; read = C, E3, E5 and G above every draw of every null")
    print("cell | C E3 E5 G | draws under (C E3 E5 G) of n | unread | back | found - planted bits/word | says")
    for name, parts in have.items():
        if "text" not in parts:
            continue

        text, found = parts["text"], verdict_of(parts)
        values = " ".join(f"{text[key]:.3f}" for key in syll.MEASURES)
        under = " ".join(str(found["under"][key]) for key in syll.MEASURES)
        says = "READ" if found["read"] else "stands on the draws there are" if found["probe"] else "not read"
        plant = ""
        if "back" in text:
            gap = text["found_bits"] - text["planted_bits"]
            why = "" if found["probe"] else " (search)" if gap < 0 else " (text)"
            plant = f" | {text['back']:.3f} ({found['back_of_read']:.2f} of the read) | {gap:+.3f}{why}"
        print(f"{name} | {values} | {under} of {found['draws']} | {text['unread']:.3f}{plant} | {says}")


def profiles() -> None:
    """The manuscript and the plant of K and of S on every stretch by syll_common.profile, clean and raw."""
    for name in (*STRETCHES, "f57r+f88v>f66r"):
        for clean in (syll_text.CLEAN, ""):
            shape = syll_text.manuscript(name, clean)
            print(f"{name} | {clean or 'raw'} | manuscript | {json.dumps(syll.profile(shape))}")
            for form in ("K", "S"):
                for language in ("latin", "italian"):
                    view = syll.View(form, language, clean=clean)
                    plant = syll.planted(shape, view, SEEDS[0])
                    shown = syll.profile(plant.text, shape) | {
                        "skipped": round(plant.skipped, 4),
                        "new": round(plant.new, 4),
                        "kinds": plant.kinds,
                    }
                    print(f"{name} | {clean or 'raw'} | plant {form} {language} | {json.dumps(shown)}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
