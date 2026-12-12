"""
{obalka}, view `tabulky`: the numbers of the envelope catalogue as tables, read from the summary its generator writes
(data/results/2026-11-01_envelope_catalog/envelope_summary.json, scripts/analysis/kolo/envelope_catalog.py), so that
remotefox/remotefox_analyza_obalka.md never types them (RemoteFox 1 Nov 2026: "so that if we perhaps reduce the
counts or options over time, we do not have to rewrite by hand"). Arguments: `tabulka`, one or a list of TABLES in the order
wanted (all of them when left out); `souhrn`, another summary as a path from the project root.

`tabulka = "radek"` with `lokus` (a line, e.g. "f66r.56") shows that line of the catalogue in the default mode as the
readable <page>_envelope.txt beside the summary has it: every word, its variants and decompositions cheapest first
with their places, readings that take the same places as one line (xN), at most `rozkladu` lines a word (6 when left
out) with how many more there are in <page>_envelope.tsv, and the legend lines of the single letters it shows.
"""

from __future__ import annotations

import re
import json
from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import as_list
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"tabulka", "souhrn", "lokus", "rozkladu"}
SUMMARY = Path("data/results/2026-11-01_envelope_catalog/envelope_summary.json")
LINE = "radek"
SHOWN = 6
IMPOSSIBLE = "impossible"
COSTS = re.compile(r"^    \d+p \d+c \d+a \d+w  (\[[^\]]*\] )?")
READINGS = re.compile(r"   x(\d+) readings")
DECOMPOSITIONS = re.compile(r", (\d+) decompositions?, ")
MODE_NAMES = {"wheel": "wheel", "bench": "bench (canon)"}
SETTING_NAMES = {"with ring 2": "with ring 2", "ring 2 input only": "ring 2 as input only"}
READING_NAMES = {
    "canon": "canon: `e` X `e` in order",
    "opener": "opener: `c` of place 16 of the row + X",
    "ligature X-first": "ligature, X before `ch` / `ee`",
    "ligature X-last": "ligature, X after `ch` / `ee`",
}


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    names = as_list(args.get("tabulka", []))
    for name in names:
        if name not in TABLES and name != LINE:
            raise ValueError(f"{{obalka}} has no table {name!r} (known: {', '.join([*TABLES, LINE])})")
    summary = Path(args.get("souhrn", SUMMARY))
    if LINE not in names:
        return [summary]
    if "lokus" not in args:
        raise ValueError(f'{{obalka}} table {LINE!r} needs the argument lokus (a line, e.g. "f66r.56")')

    return [summary, readable(summary, args["lokus"])]


def readable(summary: Path, locus: str) -> Path:
    """The readable file of the page of a line, beside the summary."""
    return summary.parent / f"{locus.split('.')[0]}_envelope.txt"


def render(args: dict, data: dict[Path, str]) -> str:
    path = Path(args.get("souhrn", SUMMARY))
    summary = json.loads(data[path])
    names = as_list(args["tabulka"]) if "tabulka" in args else list(TABLES)
    parts = []
    for name in names:
        if name == LINE:
            locus = args["lokus"]
            parts.append(line_view(locus, data[readable(path, locus)], int(args.get("rozkladu", SHOWN))))
        else:
            parts.append(TABLES[name](summary))
    return "\n\n".join(parts) + "\n"


def line_view(locus: str, text: str, shown: int) -> str:
    """
    A line of the readable file: its words with at most `shown` decomposition lines each, the rest counted, and
    the legend lines of the single letters the shown lines take.

    Raises:
        ValueError: A locus the file does not hold.
    """
    lines = text.split("\n")
    starts = [k for k, line in enumerate(lines) if line.split(" ", 1)[0] == locus and not line.startswith(" ")]
    if not starts:
        raise ValueError(f"{{obalka}}: the catalogue has no line {locus!r}")

    page = locus.split(".")[0]
    block = []
    for line in lines[starts[0] + 1 :]:
        if not line.strip():
            break
        block.append(line)

    out = [lines[starts[0]]]
    letters: list[str] = []
    for word in words_of(block):
        head, decompositions = word[0], [line for line in word[1:] if COSTS.match(line)]
        out.append(head)
        total = int(found.group(1)) if (found := DECOMPOSITIONS.search(head)) else 0
        taken = decompositions[:shown]
        out += taken
        letters += [letter for line in taken for letter in single_letters(line)]
        hidden = total - sum(int(found.group(1)) if (found := READINGS.search(line)) else 1 for line in taken)
        if hidden > 0:
            out.append(f"    … {hidden} more decompositions: {page}_envelope.tsv")

    legend = legend_of(lines)
    out += ["", "Legend:"] + [legend[letter] for letter in dict.fromkeys(letters) if letter in legend]
    sentence = f"Line `{locus}` of the envelope catalogue (wheel mode), at most {shown} decompositions per word; the whole in `{page}_envelope.txt`, all decompositions in `{page}_envelope.tsv`."
    return sentence + "\n\n```text\n" + "\n".join(out) + "\n```"


def words_of(block: list[str]) -> list[list[str]]:
    words: list[list[str]] = []
    for line in block:
        if line.startswith("  ") and not line.startswith("    "):
            words.append([line])
        elif words:
            words[-1].append(line)
    return words


def single_letters(line: str) -> list[str]:
    """The pieces of one letter of a decomposition line (the legend holds their places)."""
    pieces = COSTS.sub("", line)
    pieces = re.split(r"   (?:x\d+ readings|\{)", pieces)[0]
    return [piece.rstrip("~") for piece in pieces.split(" + ") if "(" not in piece or piece.startswith("(")]


def legend_of(lines: list[str]) -> dict[str, str]:
    """The legend of the readable file: a single letter to its line."""
    out = {}
    inside = False
    for line in lines:
        if line.startswith("Legend:"):
            inside = True
            continue
        if inside:
            if not line.startswith("  "):
                break
            out[line.strip().split(":", 1)[0]] = line
    return out


def pages_table(summary: dict) -> str:
    lines = [
        "| page | source | lines | words | variants | decompositions | decomposed words | not decomposed (with `q` / without) |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for page in summary["pages"]:
        with_q = sum(word["q"] for word in page["undecomposable"])
        source = f"`{page['source']}` ({page['reading']})"
        lines.append(
            f"| {page['page']} | {cell(source)} | {page['lines']} | {number(page['words'])} | {number(page['variants'])} | {number(page['decompositions'])} | {number(page['decomposable'])} | {with_q} / {len(page['undecomposable']) - with_q} |"
        )
    total = summary["total"]
    lines.append(
        f"| **total** | | {total['lines']} | {number(total['words'])} | {number(total['variants'])} | {number(total['decompositions'])} | {number(total['decomposable'])} | {total['undecomposable']} |"
    )
    return "\n".join(lines)


def fewest_table(summary: dict) -> str:
    pages = summary["pages"]
    sizes = sorted({size for page in pages for size in page["fewest_pieces"]}, key=size_order)
    lines = [
        "| fewest pieces | " + " | ".join(page["page"] for page in pages) + " | total |",
        "|---:|" + "---:|" * (len(pages) + 1),
    ]
    for size in sizes:
        counts = [page["fewest_pieces"].get(size, 0) for page in pages]
        label = IMPOSSIBLE if size == "None" else size
        lines.append(f"| {label} | " + " | ".join(str(count) for count in counts) + f" | {sum(counts)} |")
    return "\n".join(lines)


def undecomposable_table(summary: dict) -> str:
    words = [(page["page"], word) for page in summary["pages"] for word in page["undecomposable"]]
    stuck = [(page["page"], word) for page in summary["pages"] for word in page.get("variants_without", [])]
    lines = []
    if words:
        lines += ["| page | locus | word | `q` | why |", "|---|---|---|---|---|"]
        lines += [
            f"| {page} | {word['locus']} | `{word['written']}` | {'yes' if word['q'] else 'no'} | {cell(word['why'])} |"
            for page, word in words
        ]
    else:
        lines.append("Every word of all pages of the catalogue can be decomposed into pieces of the wheel.")
    if stuck:
        lines += ["", "Variants without a decomposition for words that decompose in another variant:", ""]
        lines += ["| page | locus | word | variants without a decomposition | why |", "|---|---|---|---:|---|"]
        lines += [
            f"| {page} | {word['locus']} | `{word['written']}` | {word['variants']} of {word['of']} | {cell(word['why'])} |"
            for page, word in stuck
        ]
    return "\n".join(lines)


def q_table(summary: dict) -> str:
    places = ", ".join(f"`{place}`" for place in summary["wheel"]["q"]) or "nowhere"
    lines = [
        f"`q` on rings 1 to 4: {places}.",
        "",
        "| page | words with `q` | fewest pieces (number of pieces: words) |",
        "|---|---:|---|",
    ]
    for page in summary["pages"]:
        found = page["q_words"]
        shape = ", ".join(
            f"{IMPOSSIBLE if size == 'None' else size}: {count}"
            for size, count in sorted(found["fewest_pieces"].items(), key=lambda item: size_order(item[0]))
        )
        lines.append(f"| {page['page']} | {found['words']} | {shape} |")
    return "\n".join(lines)


def a_family_table(summary: dict) -> str:
    lines = [
        "| word | ZL, text of paragraphs | ZL, all loci | on pages of the catalogue | whole item on the wheel | cheapest decomposition | pieces | cuts of `a` | fewest pieces without a cut of `a` |",
        "|---|---:|---:|---:|---|---|---:|---:|---:|",
    ]
    for row in summary["a_family"]:
        whole = ", ".join(f"`{place}`" for place in row["whole_items"]) or "no"
        cheapest = f"`{row['cheapest']}` ({row['cheapest_kinds']})" if row["cheapest"] else IMPOSSIBLE
        without = row["fewest_pieces_without_a_cut"] if row["fewest_pieces_without_a_cut"] is not None else IMPOSSIBLE
        lines.append(
            f"| `{row['form']}` | {number(row['zl_paragraphs'])} | {number(row['zl_every_locus'])} | {row['catalog_pages']} | {cell(whole)} | {cell(cheapest)} | {row['fewest_pieces']} | {row['cheapest_a_cuts']} | {without} |"
        )
    lines += [
        "",
        "Kinds of pieces: w = stands somewhere as a whole item, c = only as a cut of an item, a = only as a cut inside a sign of the family `a`.",
    ]
    return "\n".join(lines)


def a_family_signs_table(summary: dict) -> str:
    lines = ["| sign of the family `a` | items of rings 1 to 4 where it stands |", "|---|---|"]
    for row in summary["wheel"]["a_family_signs"]:
        lines.append(f"| `{row['sign']}` | {cell(', '.join(row['items']))} |")
    return "\n".join(lines)


def largest_table(summary: dict) -> str:
    lines = ["| page | locus | word | variants | decompositions |", "|---|---|---|---:|---:|"]
    for page in summary["pages"]:
        for word in page["largest"][:3]:
            lines.append(
                f"| {page['page']} | {word['locus']} | `{word['written']}` | {word['variants']} | {number(word['decompositions'])} |"
            )
    return "\n".join(lines)


def modes_table(summary: dict) -> str:
    sizes = sorted({size for row in summary["modes"] for size in row["fewest_pieces"]}, key=size_order)
    lines = [
        "| mode | words | variants | decompositions | decomposed words | fewest pieces "
        + " / ".join(IMPOSSIBLE if size == "None" else size for size in sizes)
        + " |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in summary["modes"]:
        name = MODE_NAMES.get(row["mode"], row["mode"]) + (" (default)" if row["default"] else "")
        shape = " / ".join(str(row["fewest_pieces"].get(size, 0)) for size in sizes)
        lines.append(
            f"| {name} | {number(row['words'])} | {number(row['variants'])} | {number(row['decompositions'])} | {number(row['decomposable'])} | {shape} |"
        )
    return "\n".join(lines)


def ring2_table(summary: dict) -> str:
    found = summary["ring2_excluded"]
    rings = ", ".join(map(str, found["rings"]))
    lines = [
        f"Ring 2 (the row) as input only: pieces only from rings {rings}, the opener only place 8 of ring 4. The cheapest decomposition of a word with ring 2 / without it.",
        "",
        "| page | decomposed words | decompositions | pieces (mean) | cuts (mean) | whole items (mean) | dearer words |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in found["pages"]:
        cells = [
            pair(row["decomposable"], number),
            pair(row["decompositions"], number),
            pair(row["mean_fewest"], decimal),
            pair(row["mean_cuts"], decimal),
            pair(row["mean_wholes"], decimal),
        ]
        lines.append(f"| {row['page']} | " + " | ".join(cells) + f" | {row['dearer']} of {row['words']} |")
    return "\n".join(lines)


def benches_table(summary: dict) -> str:
    found = summary["benches"]
    settings = list(found)
    openers = ", ".join(f"`{place}`" for place in summary["wheel"].get("openers", []))
    first = found[settings[0]]
    lines = [
        f"Words with a bench gallows (`ckh`, `cth`, `cph`, `cfh`) on the pages of the catalogue: {first['words']}. Opener on the wheel: {openers}. Cells: {' / '.join(SETTING_NAMES.get(setting, setting) for setting in settings)}.",
        "",
        "| reading of the bench | decomposes | reaches the cheapest decomposition of the word | pieces (mean) | cuts (mean) |",
        "|---|---:|---:|---:|---:|",
    ]
    for k, row in enumerate(first["readings"]):
        rows = [found[setting]["readings"][k] for setting in settings]
        cells = [
            " / ".join(str(other["decomposable"]) for other in rows),
            " / ".join(str(other["cheapest"]) for other in rows),
            " / ".join(decimal(other["mean_fewest"]) for other in rows),
            " / ".join(decimal(other["mean_cuts"]) for other in rows),
        ]
        lines.append(f"| {READING_NAMES.get(row['reading'], row['reading'])} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def pair(values: dict, shown) -> str:
    return f"{shown(values['with'])} / {shown(values['without'])}"


def decimal(value: float | None) -> str:
    return IMPOSSIBLE if value is None else f"{value:.2f}"


def size_order(size: str) -> tuple[bool, int]:
    return (size == "None", 0 if size == "None" else int(size))


def number(value: int) -> str:
    return f"{value:,}"


TABLES = {
    "stranky": pages_table,
    "kusy": fewest_table,
    "nerozlozena": undecomposable_table,
    "q": q_table,
    "rodina_a": a_family_table,
    "znaky_a": a_family_signs_table,
    "nejvic": largest_table,
    "mody": modes_table,
    "prstenec2": ring2_table,
    "lavice": benches_table,
}
