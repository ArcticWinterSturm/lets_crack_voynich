"""
The seam table in the alphabet of the wheel: what the last unit of a word says of the first unit, the beginning
and the ending of the next word, and the groups of marks of rings 1 and 3 of f57v read against it (I90 again).

RemoteFox, 21 Oct 2026: "you can recompute the seam table". The old table (seam_table_figure.py, FAKTA I90,
D18) was counted in EVA with free variants merged (t as k, sh as ch). The seam is what the cipher makes (the
state of the wheel at the end of the word before), so its table is a table of the wheel's transitions and has to
be read in the wheel's units.

Reading  only through canon_alphabet.unit_readings (the canon, remotefox/remotefox_abeceda.md): the a family
         (aiin, ain, air, ar, al, am ...) is one unit; ch = e e; a glyph written into a bench is e + X + e in
         the orders tee, ete, eet; sh is the bench with s, r or d (nine readings); a bare c before a gallows is
         also the begun bench; k and t apart, f and p apart; g = m, bare h = e, j = d, b = i n, u = an.
         A word's readings are every combination of the readings of its units; each combination weighs
         1 / (number of combinations), so a word counts once and its alternatives share that one count (words
         with more than MOST combinations keep the first MOST, uniformly; the run says how many). Every cell
         of a table is a sum of such weights. Two variants: without and with rs_hook (a bare r or s read as
         either, the written one first; RemoteFox 21 Oct 2026: the transcription mixes r and s up).
Table    neighbouring words inside a line, both of more than one glyph as written (the population of the old
         table). Row = the last unit of the first word; column = the first unit of the second word, its
         beginning (PREFIXES of word_parts, in the wheel's units) and its ending (ENDINGS below; an a-family
         unit at the end is an ending of its own). Lift = observed / expected under independence of row and
         column.
Null     the words dealt anew inside each line (same code, same filter), DEALS times; z of a cell = (lift -
         mean lift of the null) / its standard deviation (on the lift, not the count: dealing moves words off the
         line end and so changes the row sums, e.g. -am). Bits = mutual information of the table minus
         the mean of the null.
Control  none planted: the table is a description of the text; the check against chance is the z.
Text     all six stacks of metrics.STACKS (bits and the strongest cells), full tables and the figure on the
         bucket form (the last word division); hands 1, 2, 3 apart, 2 and 3 (as the old figure), 1 to 3 together.
I90      the items of rings 1 and 3 from f57v_reading.joined, cut into units the same way. A mark is an item of
         one glyph or one of f57v_reading.RED; a group is a run of marks; the word after it is the next item.
         The group fits when the start of the word after it is the commonest start the text gives after the
         last mark as an end and before the first unit of the rest of the word (bucket, hands 1 to 3 and hand
         1; places with fewer than FLOOR_I90 weighted pairs left out). With alternatives (a sh mark, a sh word,
         rs_hook) the fit is the weighted share of the combinations that fit; the group fits at 0.5 or more.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_table_canon.py > seam_table_canon_run.txt
"""

from __future__ import annotations

import re
import csv
import math
import random
import itertools
import corpus
import metrics
import word_parts
import numpy as np
import canon_alphabet as canon
import f57v_reading as reading
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter
from matplotlib.colors import LinearSegmentedColormap

TARGETS = {False: Path("../images/teorie/sev_jako_tabulka_kanon.png"), True: Path("../images/teorie/sev_jako_tabulka_kanon_rs.png")}
OLD_RUN = Path("seam_table_figure_run.txt")
RINGS = Path("f57v_prstence.tsv")
FIGURE_STACK = "bucket"
HANDS = ("123", "1", "2", "3", "23")
FIGURE_HANDS = {"123": "ruce 1 až 3", "1": "ruka 1", "2": "ruka 2", "3": "ruka 3"}
MOST = 4096
DEALS = 100
DEALS_OTHER = 20
FLOOR = 150
SHOWN = {"start": 7, "first": 13, "ending": 9}
STRONG_MIN = 20.0
TOP = 15
KEPT = 1.5
FLOOR_I90 = 5
SEED = 1
ENDINGS = sorted([("e", "e", "d", "y"), ("e", "d", "y"), ("e", "e", "y"), ("d", "y"), ("e", "y"), ("y",), ("o", "l"), ("o", "r"), ("l",), ("r",), ("n",)], key=len, reverse=True)
FEATURES = ("last", "first", "start", "ending")
TABLE_NAMES = {"start": "začátek dalšího slova", "first": "první jednotka dalšího slova", "ending": "koncovka dalšího slova"}
CUT = 2.0
DPI = 150
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
SECOND = "#52514e"
RARER = "#2a78d6"
EVEN = "#f0efec"
OFTENER = "#e34948"
NOTHING = "nic"

Word = tuple[str, ...]


def main() -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    old = old_first_tables()
    print("Seam table in the wheel's alphabet (canon_alphabet.unit_readings); weights 1/combinations of unit readings per word")
    for hook in (False, True):
        print(f"\n\n################################ rs_hook {hook} ################################")
        reader = Reader(hook)
        results = {}
        for stack in metrics.STACKS:
            deals = DEALS if stack == FIGURE_STACK else DEALS_OTHER
            print(f"\n##### stack {stack}")
            for hands in HANDS:
                text = Text(corpus.paragraphs(metrics.LAYERS[stack], hands=hands), reader)
                tables = {name: text.table(name, deals, random.Random(SEED)) for name in TABLE_NAMES}
                results[stack, hands] = (text, tables)
                print(f"  hands {hands:3}: {text.pairs:6.0f} pairs;  " + ";  ".join(f"{name} {t.bits:.3f} bits, null {t.null_bits:.3f}, above {t.bits - t.null_bits:.3f}" for name, t in tables.items()))
                if stack != FIGURE_STACK:
                    print(f"     strongest (first unit): " + "  ".join(f"-{show(r)}>{show(c)} {lift:.2f}" for r, c, lift, _, _ in tables["first"].strongest()[:8]))
            if stack == FIGURE_STACK:
                print(f"  words capped at {MOST} combinations: {len(reader.capped)} types ({', '.join(sorted(reader.capped)[:8])})")
        for hands in HANDS:
            text, tables = results[FIGURE_STACK, hands]
            print(f"\n##### {FIGURE_STACK}, hands {hands}, rs_hook {hook}: {text.pairs:.0f} pairs")
            for name, table in tables.items():
                print(f"\n  == {name}: lift (z against the null)")
                table.print()
            print(f"\n  == strongest {TOP} cells, first unit (observed >= {STRONG_MIN:.0f}): row > column  lift  z  observed")
            for r, c, lift, z, n in tables["first"].strongest()[:TOP]:
                print(f"     -{show(r):6} > {show(c):6} {lift:5.2f}  z {z:6.1f}  {n:7.1f}")
        for hands in ("23", "1"):
            compare(old.get(hands, {}), results[FIGURE_STACK, hands][1]["first"], hands)
        figure({hands: results[FIGURE_STACK, hands][1] for hands in FIGURE_HANDS}, hook)
        for hands in ("123", "1"):
            groups_i90(results[FIGURE_STACK, hands][0], reader, hands)
        if hook:
            hook_changes(base, results)
        else:
            base = results


class Reader:
    """The distributions of a word's features over its readings in the units alphabet, cached by the written word."""

    def __init__(self, rs_hook: bool) -> None:
        self.rs_hook = rs_hook
        self.cache: dict[str, dict] = {}
        self.capped: set[str] = set()

    def features(self, written: str) -> dict:
        if written not in self.cache:
            self.cache[written] = self.compute(written)
        return self.cache[written]

    def compute(self, written: str) -> dict:
        units = canon.unit_readings(written, rs_hook=self.rs_hook)
        size = math.prod(len(u) for u in units)
        if size > MOST:
            self.capped.add(written)
        combos = list(itertools.islice(itertools.product(*units), MOST))
        weight = 1 / len(combos)
        out = {name: Counter() for name in (*FEATURES, "shape")}
        for combo in combos:
            symbols = tuple(s for part in combo for s in part)
            prefix, rest, ending = split(symbols)
            out["last"][symbols[-1]] += weight
            out["first"][symbols[0]] += weight
            out["start"]["".join(prefix) or "-"] += weight
            out["ending"]["".join(ending) or "-"] += weight
            out["shape"]["".join(prefix) or NOTHING, (rest + ending)[0] if rest + ending else "-"] += weight
        return out


def split(symbols: Word) -> tuple[Word, Word, Word]:
    """Beginning, core and ending of a word in the wheel's units; an a-family unit at the end is an ending."""
    prefix = next((p for p in word_parts.PREFIXES if symbols[: len(p)] == p and len(symbols) > len(p)), ())
    rest = symbols[len(prefix) :]
    if rest and canon.A_FAMILY.fullmatch(rest[-1]):
        return prefix, rest[:-1], rest[-1:]
    ending = next((e for e in ENDINGS if rest[-len(e) :] == e and len(rest) >= len(e)), ())
    return prefix, rest[: len(rest) - len(ending)], ending


class Text:
    """The lines of one stack and hands as type ids, and the weighted tables of the seam on them."""

    def __init__(self, paragraphs: list, reader: Reader) -> None:
        self.reader = reader
        written, lines, valid = [], [], []
        for key, line in enumerate(line for paragraph in paragraphs for line in paragraph):
            for word in line:
                written.append("".join(word))
                lines.append(key)
                valid.append(len(word) > 1)
        self.types = list(dict.fromkeys(written))
        index = {w: i for i, w in enumerate(self.types)}
        self.ids = np.array([index[w] for w in written], dtype=np.int64)
        self.lines = np.array(lines, dtype=np.int64)
        self.valid = np.array(valid, dtype=bool)
        self.values = {name: list(dict.fromkeys(v for w in self.types for v in reader.features(w)[name])) for name in FEATURES}
        self.matrices = {name: self.matrix(name) for name in FEATURES}
        self.pairs = float(self.pair_ids(self.ids, self.valid)[0].size)

    def matrix(self, name: str) -> np.ndarray:
        column = {v: i for i, v in enumerate(self.values[name])}
        m = np.zeros((len(self.types), len(column)))
        for t, w in enumerate(self.types):
            for v, weight in self.reader.features(w)[name].items():
                m[t, column[v]] = weight
        return m

    def pair_ids(self, ids: np.ndarray, valid: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        keep = (self.lines[:-1] == self.lines[1:]) & valid[:-1] & valid[1:]
        return ids[:-1][keep], ids[1:][keep]

    def counts(self, name: str, ids: np.ndarray, valid: np.ndarray) -> np.ndarray:
        a, b = self.pair_ids(ids, valid)
        return self.matrices["last"][a].T @ self.matrices[name][b]

    def table(self, name: str, deals: int, rng: random.Random) -> Table:
        observed = self.counts(name, self.ids, self.valid)
        generator = np.random.default_rng(rng.randrange(2**32))
        null = []
        for _ in range(deals):
            order = np.lexsort((generator.random(self.ids.size), self.lines))
            null.append(self.counts(name, self.ids[order], self.valid[order]))
        return Table(self.values["last"], self.values[name], observed, np.array(null), SHOWN[name])

    def starts(self) -> dict[tuple[str, str], Counter]:
        """Weighted starts of the second word by (last unit of the first word, first unit of the rest of the second)."""
        a, b = self.pair_ids(self.ids, self.valid)
        pairs = Counter(zip(a.tolist(), b.tolist()))
        out: dict[tuple[str, str], Counter] = {}
        for (x, y), times in pairs.items():
            ends = self.reader.features(self.types[x])["last"]
            shapes = self.reader.features(self.types[y])["shape"]
            for end, we in ends.items():
                for (start, first), ws in shapes.items():
                    out.setdefault((end, first), Counter())[start] += times * we * ws
        return out


class Table:
    def __init__(self, rows: list[str], columns: list[str], observed: np.ndarray, null: np.ndarray, shown: int) -> None:
        self.rows, self.columns, self.observed, self.width = rows, columns, observed, shown
        with np.errstate(divide="ignore", invalid="ignore"):
            self.lift = lifts(observed)
            dealt = np.array([lifts(n) for n in null])
            mean, sd = np.nanmean(dealt, axis=0), np.nanstd(dealt, axis=0, ddof=1)
            self.z = np.where(sd > 0, (self.lift - mean) / sd, np.nan)
        self.bits = bits(observed)
        self.null_bits = float(np.mean([bits(n) for n in null]))

    def shown(self) -> tuple[list[int], list[int]]:
        row_sums, column_sums = self.observed.sum(axis=1), self.observed.sum(axis=0)
        rows = [i for i in np.argsort(-row_sums) if row_sums[i] >= FLOOR]
        return rows, list(np.argsort(-column_sums)[: self.width])

    def print(self) -> None:
        rows, columns = self.shown()
        print("          " + "".join(f"{show(self.columns[c]):>13}" for c in columns) + "      pairs")
        for r in rows:
            cells = "".join(f"{self.lift[r, c]:6.2f} ({self.z[r, c]:4.0f})" for c in columns)
            print(f"    -{show(self.rows[r]):5}" + cells + f"{self.observed[r].sum():9.0f}")

    def strongest(self) -> list[tuple[str, str, float, float, float]]:
        row_sums = self.observed.sum(axis=1)
        cells = [(self.rows[r], self.columns[c], float(self.lift[r, c]), float(self.z[r, c]), float(self.observed[r, c])) for r in range(len(self.rows)) for c in range(len(self.columns)) if self.observed[r, c] >= STRONG_MIN and row_sums[r] >= FLOOR]
        return sorted(cells, key=lambda cell: -cell[2])

    def cell(self, row: str, column: str) -> tuple[float, float, float] | None:
        if row not in self.rows or column not in self.columns:
            return None
        r, c = self.rows.index(row), self.columns.index(column)
        return float(self.lift[r, c]), float(self.z[r, c]), float(self.observed[r, c])


def lifts(table: np.ndarray) -> np.ndarray:
    """Observed / expected under independence of row and column, cell by cell."""
    return table * table.sum() / np.outer(table.sum(axis=1), table.sum(axis=0))


def bits(table: np.ndarray) -> float:
    total = table.sum()
    expected = np.outer(table.sum(axis=1), table.sum(axis=0)) / total
    nonzero = table > 0
    return float((table[nonzero] / total * np.log2(table[nonzero] / expected[nonzero])).sum())


def old_first_tables() -> dict[str, dict[tuple[str, str], float]]:
    """The old table (EVA, merged) as printed in seam_table_figure_run.txt: first glyph of the next word, hands 23 and 1."""
    out: dict[str, dict[tuple[str, str], float]] = {}
    hands, inside, columns = None, False, []
    for line in OLD_RUN.read_text().splitlines():
        if found := re.match(r"##### bucket, hands (\d+)", line):
            hands, inside = found.group(1), False
        elif "== " in line:
            inside = "první znak" in line
            columns = []
        elif inside and not columns and line.strip().endswith("pairs"):
            columns = line.split()[:-1]
        elif inside and columns and line.strip().startswith("-"):
            parts = line.split()
            for column, lift in zip(columns, parts[1:-1]):
                out.setdefault(hands, {})[parts[0][1:], column] = float(lift)
    return out


def new_ends(old: str, rows: list[str]) -> list[str]:
    """The rows of the new table an EVA last glyph of the old (merged) table stands for."""
    if old in ("n", "r", "l", "m"):
        return [r for r in rows if r == old or (canon.A_FAMILY.fullmatch(r) and r.endswith(old))]
    return [old] if old in rows else []


def new_firsts(old: str, columns: list[str]) -> list[str]:
    """The columns of the new table an EVA first glyph of the old (merged: t as k, f as p, sh as ch) table stands for."""
    wanted = {"ch": ("e", "s", "r", "d"), "k": ("k", "t"), "p": ("p", "f"), "ckh": ("k", "t", "p", "f", "e"), "a": tuple(c for c in columns if canon.A_FAMILY.fullmatch(c) or c == "a")}.get(old, (old,))
    return [c for c in wanted if c in columns]


def compare(old: dict[tuple[str, str], float], new: Table, hands: str) -> None:
    print(f"\n##### old (EVA, merged) against new, first unit, bucket, hands {hands}")
    print(f"  old top {TOP} (shown cells of seam_table_figure_run.txt), and the new cells they stand for (lift z observed, the 8 fullest); kept = some new cell >= {KEPT} with >= {STRONG_MIN:.0f} observed")
    for (row, column), lift in sorted(old.items(), key=lambda kv: -kv[1])[:TOP]:
        found = [(r, c, new.cell(r, c)) for r in new_ends(row, new.rows) for c in new_firsts(column, new.columns)]
        found = sorted(((r, c, v) for r, c, v in found if v and v[2] > 0), key=lambda f: -f[2][2])[:8]
        verdict = "kept" if any(v[0] >= KEPT and v[2] >= STRONG_MIN for _, _, v in found) else "gone"
        print(f"     -{row:3} > {column:4} {lift:5.2f}  {verdict:4}  " + "  ".join(f"-{show(r)}>{show(c)} {v[0]:.2f} ({v[1]:.0f}, {v[2]:.0f})" for r, c, v in found))
    print(f"  new top {TOP}, and the old cells they come from (lift; '.' not among the shown old cells)")
    for r, c, lift, z, n in new.strongest()[:TOP]:
        back = [(o_r, o_c, v) for (o_r, o_c), v in old.items() if r in new_ends(o_r, [r]) and c in new_firsts(o_c, [c])]
        verdict = "kept" if any(v >= KEPT for _, _, v in back) else "new" if back else "new ."
        print(f"     -{show(r):6} > {show(c):6} {lift:5.2f} z {z:5.1f}  {verdict:6} " + "  ".join(f"-{o_r}>{o_c} {v:.2f}" for o_r, o_c, v in back))


def hook_changes(base: dict, hooked: dict) -> None:
    print(f"\n##### what rs_hook changes: cells with r or s in the row or column, first unit, {FIGURE_STACK}, hands 123 (lift without -> with)")
    plain, hook = base[FIGURE_STACK, "123"][1]["first"], hooked[FIGURE_STACK, "123"][1]["first"]
    rows, columns = plain.shown()
    cells = []
    for r in rows:
        for c in range(len(plain.columns)):
            row, column = plain.rows[r], plain.columns[c]
            if row not in ("r", "s") and column not in ("r", "s"):
                continue
            before, after = plain.cell(row, column), hook.cell(row, column)
            if before and after and max(before[2], after[2]) >= STRONG_MIN:
                cells.append((abs(math.log(max(after[0], 1e-3) / max(before[0], 1e-3))), row, column, before, after))
    for _, row, column, before, after in sorted(cells, reverse=True)[:24]:
        print(f"     -{show(row):6} > {show(column):6} {before[0]:5.2f} (z {before[1]:5.1f}) -> {after[0]:5.2f} (z {after[1]:5.1f})")


def groups_i90(text: Text, reader: Reader, hands: str) -> None:
    starts = text.starts()
    rings = reading.joined(ring_items())
    print(f"\n##### I90 in the wheel's units, {FIGURE_STACK}, hands {hands}, rs_hook {reader.rs_hook}: the last mark as the end, the start of the word after")
    judged = fits = 0
    for ring in ("prstenec1", "prstenec3"):
        for marks, before, after in groups(ring, [item[0] for item in rings[ring]]):
            score, top = fit(starts, reader, marks[-1], after)
            told = "-" if score is None else ("ANO" if score >= 0.5 else "ne") + f" {score:.2f}"
            if score is not None:
                judged += 1
                fits += score >= 0.5
            print(f"     ring {ring[-1]}  [{' '.join(marks):8}] {after:10} (before it {before:9}) {told:9} text: {top}")
    print(f"     fits {fits} of {judged}")


def ring_items() -> dict[str, list[tuple[str, float, float]]]:
    """The items of the rings as f57v_turntable.ring_items reads them (that module needs quickjs)."""
    with RINGS.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    return {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}


def groups(ring: str, items: list[str]) -> list[tuple[list[str], str, str]]:
    """Runs of marks with the word before and the word after (the ring read as a circle)."""
    marked = [len(canon.GLYPHS.findall(item)) == 1 or (ring, item) in reading.RED for item in items]
    begin = marked.index(False)
    items, marked = items[begin:] + items[:begin], marked[begin:] + marked[:begin]
    out, run = [], []
    for place, (item, mark) in enumerate(zip(items, marked)):
        if mark:
            run.append(item)
            if place + 1 == len(items) or not marked[place + 1]:
                out.append((run, items[place - len(run)], items[(place + 1) % len(items)]))
                run = []
    return out


def fit(starts: dict, reader: Reader, mark: str, word: str) -> tuple[float | None, str]:
    ends = reader.features(mark)["last"]
    shapes = reader.features(word)["shape"]
    hit = weight = 0.0
    shown = ""
    for end, we in ends.items():
        for (start, first), ws in shapes.items():
            found = starts.get((end, first), Counter())
            total = sum(found.values())
            if not shown:
                shown = f"after -{show(end)} before {show(first)}: wheel {show(start)}, text ({total:.0f}): " + (", ".join(f"{show(s)} {t / total:.0%}" for s, t in found.most_common(3)) if total else "-")
            if total < FLOOR_I90:
                continue
            weight += we * ws
            hit += we * ws * (found.most_common(1)[0][0] == start)
    return (hit / weight if weight else None), shown


def figure(tables: dict[str, dict], hook: bool) -> None:
    scale = LinearSegmentedColormap.from_list("rarer to oftener", [RARER, EVEN, OFTENER])
    fig, axes = plt.subplots(len(tables), len(TABLE_NAMES), figsize=(14, 3.1 * len(tables) + 1.2), facecolor=SURFACE, width_ratios=tuple(SHOWN.values()))
    image = None
    for row, (hands, by_name) in zip(axes, tables.items()):
        for panel, (name, label) in zip(row, TABLE_NAMES.items()):
            table = by_name[name]
            image = draw(panel, table, scale)
            panel.set_title(f"{label}: {czech(table.bits - table.null_bits, 2)} bitu", fontsize=9, loc="left", color=INK, pad=8)
        row[0].set_ylabel(f"{FIGURE_HANDS[hands]}\npo slově, které končí na", fontsize=8.5, color=SECOND)
    fig.subplots_adjust(left=0.08, right=0.99, top=0.9, bottom=0.07, wspace=0.13, hspace=0.42)
    bar = fig.colorbar(image, cax=fig.add_axes((0.2, 0.03, 0.6, 0.01)), orientation="horizontal", ticks=[-2, -1, 0, 1, 2])
    bar.ax.set_xticklabels(["čtyřikrát řidčeji", "dvakrát řidčeji", "jako kdekoli", "dvakrát častěji", "čtyřikrát častěji"], fontsize=7.5, color=SECOND)
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0)
    title = "Šev jako tabulka v abecedě kola: co říká poslední jednotka slova o slově za ním"
    fig.suptitle(title + (" (r a s jako háček)" if hook else ""), fontsize=12, fontweight="bold", x=0.01, y=0.985, ha="left", color=INK)
    fig.text(0.01, 0.95, "Číslo v políčku: kolikrát častěji než jinde stojí ta věc po slově s tím koncem. Rodina a je jedna jednotka, lavice je e + znak + e, k a t zvlášť; alternativy čtení se dělí váhou.", fontsize=7.5, color=SECOND)
    fig.savefig(TARGETS[hook], dpi=DPI)
    plt.close(fig)


def draw(panel, table: Table, scale: LinearSegmentedColormap):
    rows, columns = table.shown()
    lifts = [[float(table.lift[r, c]) for c in columns] for r in rows]
    shades = [[max(-CUT, min(CUT, math.log2(lift))) if lift > 0 else -CUT for lift in lifted] for lifted in lifts]
    image = panel.imshow(shades, cmap=scale, vmin=-CUT, vmax=CUT, aspect="auto")
    for y, lifted in enumerate(lifts):
        for x, lift in enumerate(lifted):
            panel.text(x, y, czech(lift, 1), ha="center", va="center", fontsize=7, color=SURFACE if abs(shades[y][x]) > 1.4 else INK)
    labels = [NOTHING if table.columns[c] == "-" else show(table.columns[c]) for c in columns]
    panel.set_xticks(range(len(columns)), labels, fontsize=8, color=INK, family="DejaVu Sans Mono")
    panel.set_yticks(range(len(rows)), [f"-{show(table.rows[r])}" for r in rows], fontsize=8, color=INK, family="DejaVu Sans Mono")
    panel.xaxis.tick_top()
    panel.tick_params(length=0)
    panel.set_xticks([x - 0.5 for x in range(1, len(columns))], minor=True)
    panel.set_yticks([y - 0.5 for y in range(1, len(rows))], minor=True)
    panel.grid(which="minor", color=SURFACE, linewidth=2)
    panel.tick_params(which="minor", length=0)
    for side in panel.spines.values():
        side.set_visible(False)
    return image


def show(value: str) -> str:
    return "".join(f"‹{ord(ch) - canon.PRIVATE_USE}›" if ord(ch) >= canon.PRIVATE_USE else ch for ch in value)


def czech(value: float, places: int) -> str:
    return f"{value:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
