"""
The seam table in the alphabet of the wheel: what the last unit of a word says of the first unit, the beginning
and the ending of the next word, and the groups of marks of rings 1 and 3 of f57v read against it (I90 again).

RemoteFox, 21 Oct 2026: "you can recompute the seam table". The old table (seam_table_figure.py, FAKTA I90,
D18) was counted in EVA with free variants merged (t as k, sh as ch). The seam is what the cipher makes (the
state of the wheel at the end of the word before), so its table is a table of the wheel's transitions and has to
be read in the wheel's units.

Reading  box.sources set to a transcription and an alphabet profile (--transcription, --alphabet; the battery
         passes its own): by default his reading where he read the page (f49v is the only one in hands 1 to 3),
         ZL elsewhere, in the canon (remotefox/remotefox_abeceda.md): the a family (aiin, ain, air, ar, al, am ...)
         is one unit; ch = e e; a glyph written into a bench is e + X + e in the orders tee, ete, eet; sh is the
         bench with s, r, d or y (twelve readings, since 26 Oct; the run of 21 Oct had nine, without y); a bare c
         before a gallows is also the begun bench; k and t apart, f and p apart; g = m, bare h = e, j = d, b = i n,
         u = an. Every spelling of a word ({a|b} on his pages) is an equal share of the word, every combination of
         the readings of its units an equal share of the spelling, so a word counts once (spellings with more than
         MOST combinations keep the first MOST, uniformly; the run says how many). Every cell of a table is a sum
         of such weights. Beside the alphabet the same with rs_hook (a bare r or s read as either, the written one
         first; RemoteFox 21 Oct 2026: the transcription mixes r and s up). The layers of corpus.py that repair
         ZL's word division apply to the ZL pages; his pages keep his own division (box.sources.setting).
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

Battery  run(sources): the last word division only, hands 1 to 3, 1 and 2 with 3, both readers, no figure
         (scripts/analysis/run_all.py).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/sev/seam_table_canon.py --transcription zl > seam_table_canon_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import random
import argparse
import metrics
import canon_alphabet as canon
import f57v_reading as reading
import matplotlib.pyplot as plt
from pathlib import Path
from box.control import streams
from matplotlib.colors import LinearSegmentedColormap
from box import result
from box import sources
from box.language.seam_table import fit
from box.language.seam_table import MOST
from box.language.seam_table import Text
from box.language.seam_table import show
from box.language.seam_table import SHOWN
from box.language.seam_table import Table
from box.language.seam_table import Reader
from box.language.seam_table import groups
from box.language.seam_table import NOTHING
from box.language.seam_table import STRONG_MIN
from box.language.seam_table import ring_items
from box.language.seam_table import text_lines

COST = "light"
TARGETS = {False: Path("../images/teorie/sev_jako_tabulka_kanon.png"), True: Path("../images/teorie/sev_jako_tabulka_kanon_rs.png")}
OLD_RUN = Path("seam_table_figure_run.txt")
FIGURE_STACK = "bucket"
HANDS = ("123", "1", "2", "3", "23")
BATTERY_HANDS = ("123", "1", "23")
FIGURE_HANDS = {"123": "ruce 1 až 3", "1": "ruka 1", "2": "ruka 2", "3": "ruka 3"}
DEALS = 100
DEALS_OTHER = 20
TOP = 15
KEPT = 1.5
SEED = 1
TABLE_NAMES = {"start": "začátek dalšího slova", "first": "první jednotka dalšího slova", "ending": "koncovka dalšího slova"}
CELLS = (("s", "aiin"), ("air", "al"), ("ar", "am"), ("e", "k"), ("o", "r"), ("o", "l"))
HOOK_CELLS = (("s", "aiin"), ("r", "aiin"))
CUT = 2.0
DPI = 150
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
SECOND = "#52514e"
RARER = "#2a78d6"
EVEN = "#f0efec"
OFTENER = "#e34948"


def main() -> None:
    args = parse_args()
    setting = sources.using(args.transcription, args.alphabet)
    plt.rcParams["font.family"] = "DejaVu Sans"
    old = old_first_tables()
    print(sources.banner(setting.pages(hands="123", layers=metrics.LAYERS[FIGURE_STACK])))
    print("Seam table in the wheel's alphabet (box.sources: " + setting.describe() + "); weights 1/combinations of unit readings per spelling, the spellings of a word an equal share")
    for hook, reader in readers(setting):
        print(f"\n\n################################ rs_hook {hook} ################################")
        results = {}
        for stack in metrics.STACKS:
            deals = DEALS if stack == FIGURE_STACK else DEALS_OTHER
            print(f"\n##### stack {stack}")
            for hands in HANDS:
                text = seam_text(setting, stack, hands, reader)
                tables = {name: text.table(name, deals, random.Random(streams.salted_seed(SEED))) for name in TABLE_NAMES}
                results[stack, hands] = (text, tables)
                print(f"  hands {hands:3}: {text.pairs:6.0f} pairs;  " + ";  ".join(f"{name} {t.bits:.3f} bits, null {t.null_bits:.3f}, above {t.bits - t.null_bits:.3f}" for name, t in tables.items()))
                if stack != FIGURE_STACK:
                    print("     strongest (first unit): " + "  ".join(f"-{show(r)}>{show(c)} {lift:.2f}" for r, c, lift, _, _ in tables["first"].strongest()[:8]))
            if stack == FIGURE_STACK:
                print(f"  words capped at {MOST} combinations: {len(reader.capped)} types ({', '.join(sorted(reader.capped)[:8])})")
        for hands in HANDS:
            print_tables(results[FIGURE_STACK, hands], hands, hook)
        for hands in ("23", "1"):
            compare(old.get(hands, {}), results[FIGURE_STACK, hands][1]["first"], hands)
        figure({hands: results[FIGURE_STACK, hands][1] for hands in FIGURE_HANDS}, hook)
        for hands in ("123", "1"):
            groups_i90(results[FIGURE_STACK, hands][0], reader, hands)
        if hook:
            hook_changes(base, results)
        else:
            base = results


def run(setting: sources.Sources) -> result.Result:
    """The battery: the last word division only (bucket), hands 1 to 3, 1 and 2 with 3, without and with rs_hook; no figure."""
    print(sources.banner(setting.pages(hands="123", layers=metrics.LAYERS[FIGURE_STACK])))
    old = old_first_tables() if OLD_RUN.exists() else {}
    measured: dict[bool, dict] = {}
    for hook, reader in readers(setting):
        found = {hands: seam_tables(setting, hands, reader) for hands in BATTERY_HANDS}
        for hands, both in found.items():
            print_tables(both, hands, hook)
        if old and not hook:
            for hands in ("23", "1"):
                compare(old.get(hands, {}), found[hands][1]["first"], hands)
        fits = {hands: groups_i90(found[hands][0], reader, hands) for hands in ("123", "1")}
        measured[hook] = (found, fits)
    if True in measured and False in measured:
        hook_changes({(FIGURE_STACK, "123"): measured[False][0]["123"]}, {(FIGURE_STACK, "123"): measured[True][0]["123"]})
    return seam_result(measured)


def readers(setting: sources.Sources) -> list[tuple[bool, Reader]]:
    """The reader of the alphabet, and beside it the same with rs_hook (canon point 6); one reader when it is hooked already."""
    if setting.alphabet.rs_hook:
        return [(True, Reader(setting.alphabet))]
    return [(False, Reader(setting.alphabet)), (True, Reader(setting.hooked().alphabet))]


def seam_text(setting: sources.Sources, stack: str, hands: str, reader: Reader) -> Text:
    return Text(text_lines(setting.pages(hands=hands, layers=metrics.LAYERS[stack])), reader)


def seam_tables(setting: sources.Sources, hands: str, reader: Reader) -> tuple[Text, dict[str, Table]]:
    text = seam_text(setting, FIGURE_STACK, hands, reader)
    return text, {name: text.table(name, DEALS, random.Random(streams.salted_seed(SEED))) for name in TABLE_NAMES}


def print_tables(found: tuple[Text, dict[str, Table]], hands: str, hook: bool) -> None:
    text, tables = found
    print(f"\n##### {FIGURE_STACK}, hands {hands}, rs_hook {hook}: {text.pairs:.0f} pairs;  " + ";  ".join(f"{name} {t.bits:.3f} bits, null {t.null_bits:.3f}, above {t.bits - t.null_bits:.3f}" for name, t in tables.items()))
    for name, table in tables.items():
        print(f"\n  == {name}: lift (z against the null)")
        table.print()
    print(f"\n  == strongest {TOP} cells, first unit (observed >= {STRONG_MIN:.0f}): row > column  lift  z  observed")
    for r, c, lift, z, n in tables["first"].strongest()[:TOP]:
        print(f"     -{show(r):6} > {show(c):6} {lift:5.2f}  z {z:6.1f}  {n:7.1f}")


def seam_result(measured: dict[bool, tuple[dict, dict]]) -> result.Result:
    plain = measured.get(False) or measured[True]
    text, tables = plain[0]["123"]
    first = tables["first"]
    top = first.strongest()[0]
    numbers = [
        result.Number("pairs 123", text.pairs, "", "dvojic slov (ruce 1 až 3)"),
        result.Number("first bits 123", first.bits, "bitu", "první jednotka nese"),
        result.Number("first null bits 123", first.null_bits, "bitu", "nula"),
        result.Number("first above null 123", first.bits - first.null_bits, "bitu", "první jednotka nad nulou"),
        result.Number("start above null 123", tables["start"].bits - tables["start"].null_bits, "bitu", "začátek slova nad nulou"),
        result.Number("ending above null 123", tables["ending"].bits - tables["ending"].null_bits, "bitu", "koncovka nad nulou"),
        result.Number("top lift 123", top[2], "×", f"nejsilnější šev (-{show(top[0])}>{show(top[1])})"),
    ]
    numbers += cell_numbers(first, CELLS, "")
    fits, judged = plain[1]["123"]
    fits1, judged1 = plain[1]["1"]
    numbers += [result.Number("I90 fits 123", fits, "", "skupin značek sedí"), result.Number("I90 judged 123", judged, "", "skupin posouzeno"), result.Number("I90 fits 1", fits1, "", "skupin sedí, ruka 1"), result.Number("I90 judged 1", judged1, "", "skupin posouzeno, ruka 1")]
    hooked = ""
    if False in measured and True in measured:
        found, hook_fits = measured[True]
        numbers += cell_numbers(found["123"][1]["first"], HOOK_CELLS, " hook")
        numbers += [result.Number("I90 fits 123 hook", hook_fits["123"][0], "", "skupin sedí s háčkem r/s"), result.Number("I90 judged 123 hook", hook_fits["123"][1], "", "skupin posouzeno s háčkem r/s")]
        hooked = f", s háčkem `r`/`s` {hook_fits['123'][0]} z {hook_fits['123'][1]}"
    strongest = f"nejsilnější šev `-{show(top[0])}`>`{show(top[1])}` {result.czech(top[2])}× (z {result.czech(top[3])})"
    if (top[0], top[1]) != ("s", "aiin") and first.cell("s", "aiin"):
        lift_s, z_s = first.cell("s", "aiin")[:2]
        strongest += f", `-s`>`aiin` {result.czech(lift_s)}× (z {result.czech(z_s)})"
    sentence = (
        f"Poslední jednotka slova říká o první jednotce dalšího slova {result.czech(first.bits - first.null_bits)} bitu nad nulou "
        f"({result.czech(first.bits)} proti {result.czech(first.null_bits)}; ruce 1 až 3, poslední rozdělení, {result.czech(int(text.pairs))} dvojic); "
        f"{strongest}; "
        f"skupiny značek prstenců 1 a 3 (I90) sedí {fits} z {judged} (ruka 1 {fits1} z {judged1}{hooked})."
    )
    return result.Result(
        name="seam_table_canon",
        title="Tabulka švu v abecedě kola",
        question="Co říká poslední jednotka slova o první jednotce, začátku a koncovce dalšího slova, čtené v abecedě kola, a sedí na tu tabulku skupiny značek prstenců 1 a 3?",
        sentence=sentence,
        numbers=tuple(numbers),
        null=f"slova přeházená uvnitř řádku ({DEALS} losů), stejný kód a filtr; z buňky na liftu",
        check=result.Check(None, "žádná zasazená, tabulka je popis textu; proti náhodě stojí z buněk vůči přeházení slov v řádku."),
        verdict=result.DESCRIPTION,
        facts=("I145", "I90"),
        reads="jednotky abecedy kola, každé čtení každé varianty slova váhou; poslední rozdělení slov (bucket) na stránkách ZL, jeho dělení na jeho stránkách",
    )


def cell_numbers(table: Table, cells: tuple[tuple[str, str], ...], suffix: str) -> list[result.Number]:
    out = []
    for row, column in cells:
        found = table.cell(row, column)
        lift, z = found[:2] if found else (math.nan, math.nan)
        name = f"-{row}>{column}{suffix}"
        out += [result.Number(f"lift {name}", lift, "×", f"`{name.strip()}`"), result.Number(f"z {name}", z, "", f"z `{name.strip()}`")]
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    return parser.parse_args()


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


def groups_i90(text: Text, reader: Reader, hands: str) -> tuple[int, int]:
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
    return fits, judged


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


def czech(value: float, places: int) -> str:
    return f"{value:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
