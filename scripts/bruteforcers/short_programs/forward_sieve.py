"""
The sieve before any search: what a short program must do to be a cipher of this book at all, counted without a key
(RemoteFox 13 Nov 2026, on the three conditions below costing seconds a program: "v tom pripade by stalo za to tam
nacpat vsechny ne?"). No key is searched and nothing is read: a program that fails here is not worth the cracker.

Question  Per program and setting of the wheel (steps.settings): can the scribe write every letter, can a reader with
          the same wheel and the key tell the letters apart, and can the table write the words of his pages?
Measure   letters  of the 17 letters, how many have a piece the text can hold (not a gap; a piece with a numbered sign
                   or a beak in it is no piece: the book never writes them);
          apart    the written letters whose pieces no other letter writes under that setting (a letter that shares a
                   piece is lost to the reader); a setting is `strict` with 17 letters all apart, `loose` with at
                   least LOOSE letters, every written one apart; beside them the curve over APART_STEPS: the
                   settings where at least n letters are apart, the letters that share a piece lost to the reader
                   and the setting kept (so the verdict does not hang on LOOSE);
          cut     of the loose settings, those whose pieces a reader cuts a run of signs into in one way only
                   (Sardinas-Patterson over the pieces; the spaces of the page are not used, so this is the hard side);
          covers   the share of a page's words the table can write (reading.Coverage: any letters, any order), a
                   section under its best setting: among all settings, the loose ones, the strict ones. Without filler
                   (RemoteFox 6 Nov 2026) this is a necessary condition, not evidence.
Null      none: these are necessary conditions. Beside them the ceiling, every piece of the wheel at once.
Control   tests/bruteforcers/test_forward_sieve.py: the counts on books made by hand, the cut on known codes, the
          cover against reading.Coverage.
Merges    nothing: the units of the wheel's profile as box.sources gives them (sh and ch signs of the wheel, a bench
          with a gallows one sign no piece has).
Not here  programs with a state (walks, cuts by state, two turned discs, the rules of wheel_rules.py): a walk's base
          with the input `any` is its upper bound for `covers`; their own sieve is the next step.

Run from data/ (two processes):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/forward_sieve.py run --part 0 --parts 2 --results results/<dir>/forward_sieve_rows_0.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/forward_sieve.py summary results/<dir>/forward_sieve_rows_*.jsonl > results/<dir>/forward_sieve_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import argparse
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import short_programs as lamac

PAGES = ("f66r", "f58r", "f49v", "f85r1")
LETTERS = st.NP
LOOSE = 14
APART_STEPS = (10, 12, 14, 16, 17)
NEVER_WRITTEN = ("v", "vs", "vo")
SHOWN = 25
COVER_STEPS = (0.5, 0.7, 0.8, 0.9, 0.95)
LEVELS = ("any", "loose", "strict")


def main() -> None:
    args = parse_args()
    if args.command == "run":
        run(args)
    else:
        summary(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="one row per program into --results")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=None, help="only the first programs of the part (a trial)")
    runner.add_argument("--results", type=Path, required=True)
    reader = commands.add_parser("summary", help="the tables over the rows of finished parts")
    reader.add_argument("rows", type=Path, nargs="+")
    return parser.parse_args()


def run(args: argparse.Namespace) -> None:
    sieve = Sieve.of(PAGES)
    names = listed_programs()[args.part :: args.parts][: args.limit]
    done = finished(args.results)
    started = time.time()
    with args.results.open("a") as out:
        for k, (name, source) in enumerate(names):
            if name in done:
                continue
            row = sieve.row(lamac.program_named(name), source)
            out.write(json.dumps(row) + "\n")
            out.flush()
            if k % 200 == 0:
                print(f"{k}/{len(names)} {time.time() - started:.0f} s", file=sys.stderr, flush=True)


def listed_programs() -> list[tuple[str, str]]:
    """Every program of wave 1 and of the fixed cuts (the bundled lists), with the list it comes from."""
    whole = [(p["name"], "w1") for p in lamac.wave_programs()]
    cuts = [(p["name"], f"cut:{p['rule']}") for p in lamac.bundled(lamac.CUT_FILE)["programs"]]
    return whole + cuts


def finished(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {json.loads(line)["name"] for line in path.read_text().splitlines() if line}


def summary(args: argparse.Namespace) -> None:
    rows = [json.loads(line) for path in args.rows for line in path.read_text().splitlines() if line]
    ceiling = rows[0]["ceiling"]
    print(f"programs {len(rows)}; pages {', '.join(PAGES)}; words {rows[0]['words']}")
    print("ceiling (every piece of the wheel at once): " + ", ".join(f"{page} {ceiling[page]:.3f}" for page in PAGES))
    print(f"\nletters a program writes under its best setting (of {LETTERS}):")
    most = np.array([row["most_letters"] for row in rows])
    for n in range(LETTERS, -1, -1):
        if (most == n).any():
            print(f"  {n:2d}  {int((most == n).sum()):6d} programs")
    print("\nprograms with a setting that is:")
    for label, key in (
        ("strict (17 letters, all apart)", "strict"),
        (f"loose (>= {LOOSE} letters, all apart)", "loose"),
        ("loose and cut in one way", "cut"),
    ):
        print(f"  {label:34s} {sum(1 for row in rows if row[key] > 0):6d}")
    print("\nby the letters the reader tells apart (a letter that shares its piece is lost, the setting is kept):")
    print("  apart   programs with such a setting   best cover   programs covering >= 0.50   >= 0.80   the best")
    for n in APART_STEPS:
        values = np.array([row["apart_covers"][str(n)] for row in rows])
        have = sum(1 for row in rows if row["most_apart"] >= n)
        best = rows[int(values.argmax())]["name"]
        half, most_words = int((values >= 0.5).sum()), int((values >= 0.8).sum())
        print(f"  >= {n:2d}   {have:28d}   {values.max():10.3f}   {half:25d}   {most_words:7d}   {best}")
    print("\nprograms that cover at least a share of the words of all four pages, a section under its best setting:")
    print("  share   " + "  ".join(f"{level:>7s}" for level in LEVELS))
    for step in COVER_STEPS:
        counts = [sum(1 for row in rows if row["covers"][level]["all"] >= step) for level in LEVELS]
        print(f"  {step:5.2f}   " + "  ".join(f"{count:7d}" for count in counts))
    for level in ("strict", "loose", "any"):
        print(f"\nthe first by the words covered under {level} settings:")
        ranked = sorted(rows, key=lambda row: -row["covers"][level]["all"])[:SHOWN]
        for row in ranked:
            pages = " ".join(f"{row['covers'][level][page]:.2f}" for page in PAGES)
            print(
                f"  {row['covers'][level]['all']:.3f}  ({pages})  letters {row['most_letters']:2d}  strict {row['strict']:3d}  loose {row['loose']:3d}  cut {row['cut']:3d}  {row['name']}"
            )
    print("\nby output, the best cover under loose settings and how many programs have one:")
    by_output: dict[str, list[dict]] = {}
    for row in rows:
        by_output.setdefault(row["name"].split("+")[-1], []).append(row)
    for output, group in sorted(
        by_output.items(), key=lambda item: -max(row["covers"]["loose"]["all"] for row in item[1])
    ):
        best = max(group, key=lambda row: row["covers"]["loose"]["all"])
        print(
            f"  {output:11s} programs {len(group):5d}  with a loose setting {sum(1 for row in group if row['loose'] > 0):5d}  best {best['covers']['loose']['all']:.3f}  {best['name']}"
        )


@dataclass
class Sieve:
    """The wheel, its pieces and the pages' words, built once for every program."""

    composer: st.Composer
    pieces: list[tuple[str, ...]]
    held: np.ndarray
    covers: dict[str, rd.Coverage]
    ceiling: dict[str, float]

    @classmethod
    def of(cls, pages: tuple[str, ...]) -> Sieve:
        wheel = st.Wheel(fixed_cuts=True)
        universe = rd.Universe.of(wheel)
        held = np.array([text_holds(piece) for piece in universe.pieces] + [False])
        covers = {page: rd.Coverage(universe, rd.page_of(universe, rd.manuscript_sections(page))) for page in pages}
        everything = held[None, :-1]
        ceiling = {
            page: float(cover.written_by(everything)[0, cover.word_type].mean()) for page, cover in covers.items()
        }
        return cls(st.Composer(wheel), universe.pieces, held, covers, ceiling)

    def row(self, program: st.Program, source: str) -> dict:
        book = self.composer.codebook(program, "none")
        book = np.where(self.held[book], book, -1)
        written = written_letters(book)
        apart = letters_apart(book)
        every_apart = (apart == written).all(1)
        letters = written.sum(1)
        told_apart = apart.sum(1)
        strict = every_apart & (letters == LETTERS)
        loose = every_apart & (letters >= LOOSE)
        cut = np.array(
            [s for s in np.flatnonzero(loose).tolist() if cut_one_way(self.pieces_of(book[s]))], dtype=np.int64
        )
        return {
            "name": program.name,
            "source": source,
            "most_letters": int(letters.max()),
            "most_apart": int(told_apart.max()),
            "apart_covers": {str(n): self.covered(book, told_apart >= n)["all"] for n in APART_STEPS},
            "strict": int(strict.sum()),
            "loose": int(loose.sum()),
            "cut": len(cut),
            "covers": {
                "any": self.covered(book, np.ones(len(book), dtype=bool)),
                "loose": self.covered(book, loose),
                "strict": self.covered(book, strict),
            },
            "words": int(sum(len(cover.word_type) for cover in self.covers.values())),
            "ceiling": self.ceiling,
        }

    def pieces_of(self, table: np.ndarray) -> set[tuple[str, ...]]:
        return {self.pieces[x] for x in np.unique(table).tolist() if x >= 0}

    def covered(self, book: np.ndarray, settings: np.ndarray) -> dict[str, float]:
        """Per page and over all of them the share of words written, each section under its best of `settings`."""
        out, total, words = {}, 0, 0
        for page, cover in self.covers.items():
            best = int(cover.per_setting(book[settings]).max(0).sum()) if settings.any() else 0
            out[page] = best / len(cover.word_type)
            total += best
            words += len(cover.word_type)
        out["all"] = total / words
        return out


def text_holds(piece: tuple[str, ...]) -> bool:
    """The text can hold the piece: no numbered sign and no beak in it (the book never writes them)."""
    return not any(unit.startswith("@") or unit in NEVER_WRITTEN for unit in piece)


def written_letters(book: np.ndarray) -> np.ndarray:
    """[settings, 17] the letter has a piece under the setting."""
    return (book >= 0).any(2)


def letters_apart(book: np.ndarray) -> np.ndarray:
    """[settings, 17] the letter is written and shares no piece with another letter under the setting."""
    alive = book >= 0
    same = book[:, :, None, :, None] == book[:, None, :, None, :]
    same &= alive[:, :, None, :, None] & alive[:, None, :, None, :]
    shared = same.any((3, 4))
    shared[:, np.arange(LETTERS), np.arange(LETTERS)] = False
    return alive.any(2) & ~shared.any(2)


def cut_one_way(code: set[tuple[str, ...]]) -> bool:
    """Every run of signs made of the pieces is cut into them in one way only (Sardinas-Patterson)."""
    tails = dangling(code, code)
    seen: set[frozenset] = set()
    while tails:
        if tails & code:
            return False

        frozen = frozenset(tails)
        if frozen in seen:
            return True

        seen.add(frozen)
        tails = dangling(code, tails) | dangling(tails, code)
    return True


def dangling(heads: set[tuple[str, ...]], wholes: set[tuple[str, ...]]) -> set[tuple[str, ...]]:
    """What is left of a member of `wholes` after a shorter member of `heads` it begins with."""
    return {
        whole[len(head) :]
        for head in heads
        for whole in wholes
        if len(head) < len(whole) and whole[: len(head)] == head
    }


if __name__ == "__main__":
    main()
