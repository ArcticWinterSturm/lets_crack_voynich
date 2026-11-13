"""
The seam as the print of an autokey (item 7 of the wheel thread's plan, brief 6 Nov 2026): after every piece the beak
of the turning disc is aimed at the sign just written (wheel_rules, rule `aim`; RemoteFox 4 Nov: "otoč kolo po každém
znaku co zapíšeš", "chci prostě opisovat kam míří který zobáček ... opticky"). A step driven by the text: the seam
between words (the last unit of a word, the first of the next) would be its print.

coverage  Step 0, the filter. Can the short programs under the rule write the words of f58r and f66r at all?
          Without filler the true program writes nearly every word (plants 0.95 to 1.00, I283, I285, I287).
  Measure   per program the share of a page's words written along each paragraph: the family of the beak (4, as
            wheel_rules) and the start free per paragraph; a word is written when some segmentation into pieces runs
            through the turns, every piece one the program writes at the turn (any letter, any choice; gap rule
            `none`: a turn writes when it writes any letter), the turn after a piece aim_targets(); the turn carries
            to the next word, a word not written frees it (the reader does not know what it hid). An upper bound of
            any reading under the rule, the order of the letters aside (instructions_coverage.StateCoverage's
            semantics, there over two states, here over the 68 turns). Beside it, by the same code: `bare` the turn
            fixed per paragraph (the program without the step) and `ceiling` any turn for every piece (the most any
            rule that turns the disc between pieces could write).
            `plain.q1` .. `plain.q4`, `plain.same` (PLAIN_RULES; RemoteFox 10 Nov 2026: "zobáček na 3 nastavíš na "o"
            ve 2"; the forward sieve of 13 Nov 2026): the turn after a piece is the place of the plain letter that wrote
            it (wheel_rules.plain_places), so a piece depends on its letter and on the letter before.
  Programs  q1..q4, 1 to MAX_STEPS steps, P-A, bench2 only last (steps.programs), positions deduplicated; outputs
            `item`, `sign` and the 34 fixed cuts; programs that write the plain text left out; books deduplicated by
            fingerprint over the four families.
  Null      none: without filler coverage is a necessary condition (I283, I285).
  Control   per rule the program best on each page writes a plant of that page's shape through the same VM program
            (wheel_rules.write: Latin in 17 classes, 4 % slips, no filler); the same coverage on it must give 0.95 to
            1.00, and the VM's reading of a clean plant reads every word (tests).
  Merges    nothing beyond the wheel's units (vm2.lattices.chains_of); a word with several spellings counts when one
            of them is written.

seam      Step 1, the seam without a key. Plants without filler written through the VM by one program three ways:
          under the aim rule, without any step (the turn fixed per paragraph) and under a random step (wheel_rules
          `aim:random`: after every piece a turn drawn per cell among the live turns, blind to the sign written).
  Table     neighbouring words inside a line, both of more than one glyph; row = the last unit of a word, column =
            the first of the next (I145's population), in the wheel's units with a run of the a family (a, i..., then
            n, r, l or m) joined into one unit as in the canon, the same function on plants and manuscript.
  Measure   bits = mutual information of the table less the mean over DEALS deals of the words inside each line (I145's
            null); shape = the correlation of log2 lift with the manuscript's over the cells both count MIN_CELL
            times, and of the manuscript's strong seams (lift >= 2 on MIN_STRONG pairs) the share the plant also
            lifts to 1.5 or more.
  Manuscript every page of hands 1 to 3 (box.sources.pages, his reading where there is one) and f58r + f66r alone.
  Prediction (written before the run) the aim makes a seam clearly stronger than no step and the random step (both
            near 0 bits above the null); whether its shape is nearer the manuscript's than theirs is open.

Text      his reading where there is one (box.sources), f58r and f66r, unsure "defined".

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/seam_autokey.py coverage --part 0 --parts 4 --rows results/<dir>/coverage_part0.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/seam_autokey.py summarise results/<dir>/coverage_part*.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/seam_autokey.py seam --programs q1+below+item:last.ahead
"""

from __future__ import annotations

import json
import random
import hashlib
import argparse
import itertools
import collections
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from vm2 import lattices
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr

PAGES = ("f58r", "f66r")
OUTPUTS = ("item", "sign", *st.FIXED_CUTS)
RULES = (*wr.AIMS, "bare", "ceiling")
PLACE_RULES = (wr.AIM_PLACE, "bare")
PLAIN_RULES = (*wr.AIM_PLAINS, "bare", "ceiling")
STEP_RULES = (*wr.AIMS, wr.AIM_PLACE, *wr.AIM_PLAINS)
GAP = "none"
BATCH = 128
SHOWN = 3
PLANT_ERRORS = 0.04
PLANT_SEED = 7110
PLANT_LETTERS = 8000
PLANT_TRIES = 40
LOST_MAX = 0.3
POSITION_FIELDS = ("ring", "cell", "item", "sign", "bench", "alive")
SEAM_PLANTS = 12
DEALS = 20
MIN_CELL = 5
MIN_STRONG = 20
STRONG = 2.0
LIFTED = 1.5
A_TAILS = ("n", "r", "l", "m")
SHOWN_SEAMS = 8


def main() -> None:
    args = parse_args()
    wheel = st.Wheel(fixed_cuts=True)
    composer = st.Composer(wheel)
    universe = rd.Universe.of(wheel)
    pages = [PageWords.of(universe, name) for name in args.pages]
    if args.command == "coverage":
        for page in pages:
            print(sources.banner(sources.page(page.name)), flush=True)
        measure(composer, universe, pages, args.part, args.parts, args.rows, args.limit, tuple(args.rules))
    elif args.command == "summarise":
        summarise(composer, universe, pages, args.files)
    elif args.command == "seam":
        seam(composer, universe, pages[0], args.programs, args.plants)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    sub = p.add_subparsers(dest="command", required=True)
    cov = sub.add_parser("coverage")
    cov.add_argument("--part", type=int, default=0, help="this part of the positions (every parts-th from it)")
    cov.add_argument("--parts", type=int, default=1)
    cov.add_argument("--limit", type=int, default=0, help="only the first n positions of the part (a timing probe)")
    cov.add_argument("--rows", required=True, help="jsonl: one row per distinct book")
    cov.add_argument(
        "--rules", type=lambda s: s.split(","), default=list(RULES), help=f"of RULES, {PLACE_RULES} or {PLAIN_RULES}"
    )
    summ = sub.add_parser("summarise")
    summ.add_argument("files", nargs="+")
    sea = sub.add_parser("seam")
    sea.add_argument("--programs", type=lambda s: s.split(","), required=True, help="program:aim, comma separated")
    sea.add_argument("--plants", type=int, default=SEAM_PLANTS, help="plants of the page's shape pooled per way")
    for q in (cov, summ, sea):
        q.add_argument("--pages", type=lambda s: s.split(","), default=list(PAGES))
    return p.parse_args()


def measure(
    composer: st.Composer,
    universe: rd.Universe,
    pages: list[PageWords],
    part: int,
    parts: int,
    rows_path: str,
    limit: int,
    rules: tuple[str, ...],
) -> None:
    """Every distinct book of this part's positions; per book one row with its coverage per page and rule."""
    positions = list(unique_positions(composer).values())
    mine = positions[part::parts]
    if limit:
        mine = mine[:limit]
    print(
        json.dumps({"positions": len(positions), "part": part, "parts": parts, "positions_here": len(mine)}), flush=True
    )
    seen: set[str] = set()
    pending: list[tuple[str, int, list[np.ndarray]]] = []
    plain_text = 0
    progress = report.Progress(report.job_name(), total=len(mine), unit="position")
    with open(rows_path, "w") as rows:
        for programs in mine:
            inp, steps = programs[0]
            progress.advance(1, st.Program(inp, steps, "item").name)
            places = [p[:, :, 0] for p in wr.piece_places(composer, st.Program(inp, steps, "item"))]
            for output in OUTPUTS:
                book = composer.codebook(st.Program(inp, steps, output), GAP)
                if st.identity(composer.wheel, book):
                    plain_text += len(programs)
                    continue
                families = [rd.trimmed(np.ascontiguousarray(book[wr.family_slice(f)]), 1) for f in wr.FAMILIES]
                if not any((b >= 0).any() for b in families):
                    continue
                mark = book_mark(families)
                if mark in seen:
                    continue
                seen.add(mark)
                pending.append((st.Program(inp, steps, output).name, len(programs), families, mark[:32], places))
            if len(pending) >= BATCH:
                flush(pages, universe, pending, rows, rules)
                pending = []
        if pending:
            flush(pages, universe, pending, rows, rules)
    progress.finish()
    print(json.dumps({"books": len(seen), "dropped_plain_text_programs": plain_text}), flush=True)


def unique_positions(composer: st.Composer) -> dict[str, list[tuple[str, tuple[str, ...]]]]:
    """The fixed-quarter inputs and steps of every program, grouped by the position they end on (dead ones left out)."""
    sequences = sorted({(p.input, p.steps) for p in st.programs(outputs=("item",)) if p.input != "any"})
    out: dict[str, list] = collections.defaultdict(list)
    for inp, steps in sequences:
        pos = composer.position(inp, steps)
        if not pos.alive.any():
            continue
        mark = hashlib.sha256(b"".join(np.ascontiguousarray(getattr(pos, f)).tobytes() for f in POSITION_FIELDS))
        out[mark.hexdigest()].append((inp, steps))
    return out


def book_mark(families: list[np.ndarray]) -> str:
    digest = hashlib.sha256()
    for book in families:
        digest.update(str(book.shape).encode() + np.ascontiguousarray(book, dtype=np.int64).tobytes())
    return digest.hexdigest()


def flush(pages: list[PageWords], universe: rd.Universe, pending: list, rows, rules: tuple[str, ...]) -> None:
    books = [families for _, _, families, _, _ in pending]
    places = [p for *_, p in pending]
    scores = {page.name: page.coverage(universe, books, rules, places) for page in pages}
    for k, (name, programs, _, mark, _) in enumerate(pending):
        row = {"program": name, "programs": programs, "group": group_of(name.split("+")[-1]), "mark": mark}
        row["scores"] = {page: {rule: round(float(v[k]), 4) for rule, v in got.items()} for page, got in scores.items()}
        rows.write(json.dumps(row) + "\n")
    rows.flush()


def group_of(output: str) -> str:
    return output if output in ("item", "sign") else "cut"


@dataclass
class PageWords:
    """A page's word types as spans over the universe's pieces (reading.Coverage), its paragraphs and words."""

    name: str
    sections: list
    lines: list
    types: list[tuple[int, list[tuple[int, int, int]]]]
    word_type: np.ndarray
    bounds: list[int]

    @classmethod
    def of(cls, universe: rd.Universe, name: str) -> PageWords:
        return cls.of_sections(universe, name, rd.manuscript_sections(name), rd.manuscript_lines(name))

    @classmethod
    def of_sections(cls, universe: rd.Universe, name: str, sections: list, lines: list) -> PageWords:
        cov = rd.Coverage(universe, rd.page_of(universe, sections, lines=lines))
        types = [(end, sorted(spans)) for end, spans in cov.types]
        return cls(name, sections, lines, types, cov.word_type, cov.bounds)

    @property
    def words(self) -> int:
        return len(self.word_type)

    def coverage(
        self,
        universe: rd.Universe,
        books: list[list[np.ndarray]],
        rules: tuple[str, ...] = RULES,
        places: list[list[np.ndarray]] | None = None,
        table: tuple[int, ...] = (),
    ) -> dict[str, np.ndarray]:
        """
        Per rule the share of the page's words each book writes (module). places: per book and family [68, 17] the
        place of the row the rule `place` aims at (wheel_rules.piece_places); table: the rule `table`'s entries.
        """
        needed = sorted({piece for _, spans in self.types for _, _, piece in spans})
        has, alive = presence(books, needed, len(universe.pieces))
        index = {piece: k for k, piece in enumerate(needed)}
        out = {}
        for rule in rules:
            if rule in ("bare", "ceiling"):
                moves = None
            elif rule == wr.AIM_PLACE:
                moves = transitions(books, places, needed, len(universe.pieces))
            elif rule in wr.AIM_PLAINS:
                after = [[wr.plain_places(rule)] * len(families) for families in books]
                moves = transitions(books, after, needed, len(universe.pieces))
            else:
                moves = moves_of(universe, needed, rule, table)
            per = self.written(has, alive, index, rule, moves)
            per = per.reshape(len(books), len(books[0]), -1).max(1)
            out[rule] = per.sum(1) / self.words
        return out

    def written(self, has: np.ndarray, alive: np.ndarray, index: dict, rule: str, moves) -> np.ndarray:
        """[rows, paragraphs] the words each row (book x family) writes along each paragraph under the rule."""
        rows = alive.shape[0]
        out = np.zeros((rows, len(self.bounds) - 1), dtype=np.int64)
        for k, (a, b) in enumerate(zip(self.bounds, self.bounds[1:])):
            if rule == "bare":
                count = np.zeros(alive.shape, dtype=np.int64)
                for w in range(a, b):
                    count += self.reach(has, alive, index, self.word_type[w], None)
                out[:, k] = count.max(1)
                continue
            state = alive
            for w in range(a, b):
                end = self.reach(has, state, index, self.word_type[w], moves if rule != "ceiling" else "free", alive)
                ok = end.any(1)
                out[:, k] += ok
                state = np.where(ok[:, None], end, alive)
        return out

    def reach(self, has, state, index, ty: int, moves, alive=None) -> np.ndarray:
        """
        [rows, 68] the turns a word of type ty can end on from `state`: moves None keeps the turn (the bare
        program), "free" lets any live turn take the next piece, a dict (transitions) the moves of the rule `place`
        per piece, else the rule's groups per piece.
        """
        end, spans = self.types[ty]
        reach = np.zeros((end + 1, *state.shape), dtype=bool)
        reach[0] = state
        for a, b, piece in spans:
            got = reach[a] & has[index[piece]]
            if moves is None:
                reach[b] |= got
            elif isinstance(moves, str):
                reach[b] |= got.any(1)[:, None] & alive
            elif isinstance(moves, dict):
                rows, turns, targets = moves[index[piece]]
                hit = reach[a][rows, turns]
                reach[b][rows[hit], targets[hit]] = True
            else:
                groups = moves[index[piece]]
                if groups is None:
                    reach[b] |= got
                    continue
                for target, mask in groups:
                    reach[b][:, target] |= got[:, mask].any(1)
        return reach[end]


def presence(books: list[list[np.ndarray]], needed: list[int], size: int) -> tuple[np.ndarray, np.ndarray]:
    """[needed pieces, rows, 68] the piece is written at the turn; [rows, 68] the turn writes anything."""
    rows = sum(len(families) for families in books)
    lut = np.full(size + 1, -1, dtype=np.int64)
    lut[needed] = np.arange(len(needed))
    has = np.zeros((len(needed), rows, wr.FAMILY), dtype=bool)
    alive = np.zeros((rows, wr.FAMILY), dtype=bool)
    for r, book in enumerate(b for families in books for b in families):
        alive[r] = (book >= 0).any((1, 2))
        ids = lut[book.reshape(wr.FAMILY, -1)]
        turn, cell = np.nonzero(ids >= 0)
        has[ids[turn, cell], r, turn] = True
    return has, alive


def transitions(books: list[list[np.ndarray]], places: list[list[np.ndarray]], needed: list[int], size: int) -> dict:
    """Per needed piece (its index) the rows, turns and the turns after it under the rule `place`, each move once."""
    rows = sum(len(families) for families in books)
    lut = np.full(size + 1, -1, dtype=np.int64)
    lut[needed] = np.arange(len(needed))
    keys = []
    flat = ((b, p) for families, targets in zip(books, places) for b, p in zip(families, targets))
    for r, (book, place) in enumerate(flat):
        ids = lut[book]
        turn, letter, choice = np.nonzero(ids >= 0)
        piece = ids[turn, letter, choice]
        after = place[turn, letter]
        keep = after >= 0
        keys.append(((piece[keep] * rows + r) * wr.FAMILY + turn[keep]) * wr.FAMILY + after[keep])
    key = np.unique(np.concatenate(keys)) if keys else np.zeros(0, dtype=np.int64)
    after = key % wr.FAMILY
    turn = key // wr.FAMILY % wr.FAMILY
    row = key // wr.FAMILY**2 % rows
    piece = key // (wr.FAMILY**2 * rows)
    bounds = np.searchsorted(piece, np.arange(len(needed) + 1))
    return {k: (row[a:b], turn[a:b], after[a:b]) for k, (a, b) in enumerate(itertools.pairwise(bounds))}


def moves_of(universe: rd.Universe, needed: list[int], aim: str, table: tuple[int, ...] = ()) -> list:
    """Per needed piece: None (the turn stays) or [(target turn, mask of the turns that go there)]."""
    targets = wr.aim_targets(tuple(universe.pieces), aim, table)
    out = []
    for piece in needed:
        row = targets[piece]
        if (row == np.arange(wr.FAMILY)).all():
            out.append(None)
            continue
        out.append([(int(t), row == t) for t in np.unique(row)])
    return out


def summarise(composer: st.Composer, universe: rd.Universe, pages: list[PageWords], paths: list[str]) -> None:
    """Per output group and rule the coverage over every distinct book, the best programs, the plants of the best."""
    by_mark: dict[str, dict] = {}
    for path in paths:
        with open(path) as rows_file:
            for line in rows_file:
                row = json.loads(line)
                if row["mark"] in by_mark:
                    by_mark[row["mark"]]["programs"] += row["programs"]
                else:
                    by_mark[row["mark"]] = row
    rows = list(by_mark.values())
    names = [page.name for page in pages]
    rules = tuple(rows[0]["scores"][names[0]])
    groups = sorted({row["group"] for row in rows}) + ["all"]
    print(json.dumps({"books": len(rows), "programs": sum(r["programs"] for r in rows)}), flush=True)
    for group in groups:
        mine = [r for r in rows if group in ("all", r["group"])]
        for rule in rules:
            out = {"group": group, "rule": rule, "books": len(mine)}
            for page in names:
                v = np.array([r["scores"][page][rule] for r in mine])
                gain = v - np.array([r["scores"][page]["bare"] for r in mine])
                out[page] = {
                    "median": round(float(np.median(v)), 4),
                    "p99": round(float(np.quantile(v, 0.99)), 4),
                    "max": round(float(v.max()), 4),
                    "gain_median": round(float(np.median(gain)), 4),
                    "gain_max": round(float(gain.max()), 4),
                }
            print(json.dumps(out), flush=True)
    print(flush=True)
    for rule in rules:
        for page in names:
            best = sorted(rows, key=lambda r: -r["scores"][page][rule])[:SHOWN]
            for r in best:
                print("  " + json.dumps({"rule": rule, "page": page, "program": r["program"], **r["scores"][page]}))
    print(flush=True)
    for rule in (r for r in rules if r in STEP_RULES):
        for page in pages:
            best = max(rows, key=lambda r: r["scores"][page.name][rule])
            row = {
                "rule": rule,
                "page": page.name,
                "program": best["program"],
                "manuscript": best["scores"][page.name][rule],
            }
            row |= plant_coverage(composer, universe, page, best["program"], rule)
            print(json.dumps(row), flush=True)


def plant_coverage(composer: st.Composer, universe: rd.Universe, page: PageWords, program: str, rule: str) -> dict:
    """A plant of the page's shape written by the program under the rule through the VM, clean and with slips."""
    parts = program.split("+")
    bound = wr.bind(composer, universe, st.Program(parts[0], tuple(parts[1:-1]), parts[-1]), GAP)
    rules = wr.Rules(aim=rule)
    plain = [int(x) for x in pl.latin_letters(PLANT_LETTERS)]
    out = {}
    for name, errors in (("clean", 0.0), ("slips", PLANT_ERRORS)):
        made = write_plant(universe, bound, rules, page, plain, errors, PLANT_SEED)
        if made is None:
            out[f"plant_{name}"] = None
            continue
        family, written = made
        planted = PageWords.of_sections(universe, page.name, written.sections, page.lines)
        got = planted.coverage(universe, [bound.books], (rule, "bare"), [[q[:, :, 0] for q in bound.places]])
        out[f"plant_{name}_family"] = family
        out[f"plant_{name}"] = round(float(got[rule][0]), 4)
        out[f"plant_{name}_bare"] = round(float(got["bare"][0]), 4)
        out[f"left_out_{name}"] = round(written.left_out / max(1, written.left_out + written.written), 3)
    return out


def write_plant(
    universe: rd.Universe, bound: wr.Bound, rules: wr.Rules, page: PageWords, plain: list[int], errors: float, seed: int
):
    """The first family and draw (start per paragraph, permutation of the classes) the VM writes with few letters lost."""
    rng = random.Random(seed)
    shape = [[max(1, len(w[0])) for w in s] for s in page.sections]
    units = pl.UnitsOfPage.of(page.sections)
    for family in sorted(wr.FAMILIES, key=lambda f: -int(bound.alive(f).sum())):
        alive = np.flatnonzero(bound.alive(family))
        if not len(alive):
            continue
        for _ in range(PLANT_TRIES):
            perm = np.random.default_rng(rng.randrange(1 << 30)).permutation(pl.ALPHABET)
            letters = [int(perm[x]) for x in plain]
            starts = [int(rng.choice(alive)) for _ in page.sections]
            try:
                made = wr.write(
                    universe, bound, family, rules, shape, page.lines, letters, starts, rng, errors=errors, units=units
                )
            except wr.DeadTurn:
                continue
            if made.left_out / max(1, made.left_out + made.written) <= LOST_MAX:
                return family, made
    return None


def seam(composer: st.Composer, universe: rd.Universe, page: PageWords, programs: list[str], plants: int) -> None:
    """Step 1 (module): the seam of plants written three ways against the manuscript's."""
    rng = random.Random(PLANT_SEED)
    references = {
        "book hands 123": seam_of(book_lines(), rng),
        "f58r+f66r": seam_of(page_lines(page) + page_lines(PageWords.of(universe, "f66r")), rng),
    }
    for name, ref in references.items():
        print(json.dumps({"manuscript": name, **summary_of(ref), "strongest": strongest(ref["counts"])}), flush=True)
    print(
        f"Prediction: {__doc__.split('Prediction (written before the run) ')[1].split(chr(10) + chr(10))[0]}",
        flush=True,
    )
    plain = [int(x) for x in pl.latin_letters(PLANT_LETTERS * 4)]
    progress = report.Progress(report.job_name(), total=len(programs) * 3, unit="way")
    for spec in programs:
        program, aim = spec.split(":")
        parts = program.split("+")
        bound = wr.bind(composer, universe, st.Program(parts[0], tuple(parts[1:-1]), parts[-1]), GAP)
        for way, rules in (
            ("aim", wr.Rules(aim=aim)),
            ("no step", wr.Rules()),
            ("random step", wr.Rules(aim=wr.AIM_RANDOM)),
        ):
            progress.advance(1, f"{program} {way}")
            lines, families, lost = [], collections.Counter(), []
            for k in range(plants):
                at = (k * PLANT_LETTERS // 2) % (len(plain) - PLANT_LETTERS)
                made = write_plant(
                    universe, bound, rules, page, plain[at : at + PLANT_LETTERS], PLANT_ERRORS, PLANT_SEED + k
                )
                if made is None:
                    continue
                family, written = made
                families[family] += 1
                lost.append(written.left_out / max(1, written.left_out + written.written))
                lines += page_lines(PageWords.of_sections(universe, page.name, written.sections, page.lines))
            row = {
                "program": program,
                "aim": aim,
                "way": way,
                "plants": sum(families.values()),
                "families": dict(families),
            }
            if not lines:
                print(json.dumps(row | {"no_plant": True}), flush=True)
                continue
            got = seam_of(lines, rng)
            row |= {"lost": round(float(np.mean(lost)), 3), **summary_of(got)}
            for name, ref in references.items():
                row[name] = shape_against(got["counts"], ref["counts"])
            row["strongest"] = strongest(got["counts"])
            print(json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


def book_lines() -> list[list[tuple[str, ...]]]:
    """Every line of hands 1 to 3 as words of seam units (his reading where there is one)."""
    out = []
    for book_page in sources.pages(hands="123"):
        for paragraph in book_page.paragraphs:
            for line in paragraph:
                out.append([seam_units(lattices.chains_of(w, bench_units=True)[0]) for w in line])
    return out


def page_lines(page: PageWords) -> list[list[tuple[str, ...]]]:
    """The page's lines (paragraph, line) as words of seam units, first spelling."""
    out: dict[tuple[int, int], list] = {}
    for k, (section, lines) in enumerate(zip(page.sections, page.lines)):
        for word, line in zip(section, lines):
            out.setdefault((k, line), []).append(seam_units(word[0]))
    return list(out.values())


def seam_units(chain) -> tuple[str, ...]:
    """A chain's units as the wheel's units, a run of the a family joined into one unit (the canon's)."""
    units = [x for unit in chain for x in unit[0][0]]
    out, k = [], 0
    while k < len(units):
        if units[k] != "a":
            out.append(units[k])
            k += 1
            continue
        j = k + 1
        while j < len(units) and units[j] == "i":
            j += 1
        if j < len(units) and units[j] in A_TAILS:
            j += 1
        out.append("".join(units[k:j]))
        k = j
    return tuple(out)


def seam_of(lines: list[list[tuple[str, ...]]], rng: random.Random) -> dict:
    """The seam's pairs counted, their mutual information and the mean of DEALS deals inside the lines."""
    pairs = seam_pairs(lines)
    null = []
    for _ in range(DEALS):
        dealt = []
        for line in lines:
            line = list(line)
            rng.shuffle(line)
            dealt.append(line)
        null.append(mutual_information(seam_pairs(dealt)))
    return {"counts": collections.Counter(pairs), "bits": mutual_information(pairs), "null": float(np.mean(null))}


def seam_pairs(lines: list[list[tuple[str, ...]]]) -> list[tuple[str, str]]:
    return [
        (a[-1], b[0])
        for line in lines
        for a, b in itertools.pairwise(line)
        if len("".join(a)) > 1 and len("".join(b)) > 1
    ]


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    if not pairs:
        return 0.0
    n = len(pairs)
    joint = collections.Counter(pairs)
    rows = collections.Counter(a for a, _ in pairs)
    cols = collections.Counter(b for _, b in pairs)
    return float(sum(c / n * np.log2(c * n / (rows[a] * cols[b])) for (a, b), c in joint.items()))


def summary_of(seam_: dict) -> dict:
    return {
        "pairs": sum(seam_["counts"].values()),
        "bits": round(seam_["bits"], 3),
        "null": round(seam_["null"], 3),
        "above": round(seam_["bits"] - seam_["null"], 3),
    }


def lifts(counts: collections.Counter) -> dict[tuple[str, str], tuple[float, int]]:
    n = sum(counts.values())
    rows, cols = collections.Counter(), collections.Counter()
    for (a, b), c in counts.items():
        rows[a] += c
        cols[b] += c
    return {(a, b): (c * n / (rows[a] * cols[b]), c) for (a, b), c in counts.items()}


def shape_against(counts: collections.Counter, reference: collections.Counter) -> dict:
    """The plant's lifts against the manuscript's: correlation of log2 lift on shared cells, strong seams kept."""
    mine, ref = lifts(counts), lifts(reference)
    shared = [cell for cell in mine if mine[cell][1] >= MIN_CELL and ref.get(cell, (0, 0))[1] >= MIN_CELL]
    corr = None
    if len(shared) >= 3:
        x = np.log2([mine[c][0] for c in shared])
        y = np.log2([ref[c][0] for c in shared])
        if x.std() > 0 and y.std() > 0:
            corr = round(float(np.corrcoef(x, y)[0, 1]), 3)
    rows = collections.Counter()
    cols = collections.Counter()
    for (a, b), c in counts.items():
        rows[a] += c
        cols[b] += c
    strong = [c for c, (lift, n) in ref.items() if n >= MIN_STRONG and lift >= STRONG]
    seen = [c for c in strong if rows[c[0]] >= MIN_CELL and cols[c[1]] >= MIN_CELL]
    kept = [c for c in seen if mine.get(c, (0.0, 0))[0] >= LIFTED]
    return {
        "shared_cells": len(shared),
        "log_lift_corr": corr,
        "strong": len(strong),
        "strong_seen": len(seen),
        "strong_kept": len(kept),
    }


def strongest(counts: collections.Counter) -> list[str]:
    best = sorted(((lift, n, cell) for cell, (lift, n) in lifts(counts).items() if n >= MIN_STRONG), reverse=True)
    return [f"-{a}>{b} {lift:.2f} ({n})" for lift, n, (a, b) in best[:SHOWN_SEAMS]]


if __name__ == "__main__":
    main()
