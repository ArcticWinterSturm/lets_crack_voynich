"""
{obalka}, view `tabulky`: the numbers of the envelope catalogue as tables, read from the summary its generator writes
(data/results/2026-11-01_envelope_catalog/envelope_summary.json, scripts/analysis/kolo/envelope_catalog.py), so that
remotefox/remotefox_analyza_obalka.md never types them (RemoteFox 1 Nov 2026: „ať když časem třeba zredukujeme ty
počty nebo možnosti, tak nemusíme přepisovat ručně“). Arguments: `tabulka`, one or a list of TABLES in the order
wanted (all of them when left out); `souhrn`, another summary as a path from the project root.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools.site.directives.rows import cell
from tools.site.directives.rows import as_list
from tools.site.directives.rows import check_arguments

ARGUMENTS = {"tabulka", "souhrn"}
SUMMARY = Path("data/results/2026-11-01_envelope_catalog/envelope_summary.json")


def depends(args: dict) -> list[Path]:
    check_arguments(args, ARGUMENTS)
    for name in as_list(args.get("tabulka", [])):
        if name not in TABLES:
            raise ValueError(f"{{obalka}} has no table {name!r} (known: {', '.join(TABLES)})")

    return [Path(args.get("souhrn", SUMMARY))]


def render(args: dict, data: dict[Path, str]) -> str:
    summary = json.loads(data[Path(args.get("souhrn", SUMMARY))])
    names = as_list(args["tabulka"]) if "tabulka" in args else list(TABLES)
    return "\n\n".join(TABLES[name](summary) for name in names) + "\n"


def pages_table(summary: dict) -> str:
    lines = [
        "| stránka | zdroj | řádků | slov | variant | rozkladů | rozložených slov | nerozložených (s `q` / bez) |",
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
        f"| **celkem** | | {total['lines']} | {number(total['words'])} | {number(total['variants'])} | {number(total['decompositions'])} | {number(total['decomposable'])} | {total['undecomposable']} |"
    )
    return "\n".join(lines)


def fewest_table(summary: dict) -> str:
    pages = summary["pages"]
    sizes = sorted({size for page in pages for size in page["fewest_pieces"]}, key=size_order)
    lines = [
        "| nejméně kusů | " + " | ".join(page["page"] for page in pages) + " | celkem |",
        "|---:|" + "---:|" * (len(pages) + 1),
    ]
    for size in sizes:
        counts = [page["fewest_pieces"].get(size, 0) for page in pages]
        label = "nejde" if size == "None" else size
        lines.append(f"| {label} | " + " | ".join(str(count) for count in counts) + f" | {sum(counts)} |")
    return "\n".join(lines)


def undecomposable_table(summary: dict) -> str:
    words = [(page["page"], word) for page in summary["pages"] for word in page["undecomposable"]]
    stuck = [(page["page"], word) for page in summary["pages"] for word in page.get("variants_without", [])]
    lines = []
    if words:
        lines += ["| stránka | lokus | slovo | `q` | proč |", "|---|---|---|---|---|"]
        lines += [
            f"| {page} | {word['locus']} | `{word['written']}` | {'ano' if word['q'] else 'ne'} | {cell(word['why'])} |"
            for page, word in words
        ]
    else:
        lines.append("Každé slovo všech stránek katalogu jde rozložit na kusy kola.")
    if stuck:
        lines += ["", "Varianty bez rozkladu u slov, která se rozloží v jiné variantě:", ""]
        lines += ["| stránka | lokus | slovo | variant bez rozkladu | proč |", "|---|---|---|---:|---|"]
        lines += [
            f"| {page} | {word['locus']} | `{word['written']}` | {word['variants']} z {word['of']} | {cell(word['why'])} |"
            for page, word in stuck
        ]
    return "\n".join(lines)


def q_table(summary: dict) -> str:
    places = ", ".join(f"`{place}`" for place in summary["wheel"]["q"]) or "nikde"
    lines = [
        f"`q` na prstencích 1 až 4: {places}.",
        "",
        "| stránka | slov s `q` | nejméně kusů (počet kusů: slov) |",
        "|---|---:|---|",
    ]
    for page in summary["pages"]:
        found = page["q_words"]
        shape = ", ".join(
            f"{'nejde' if size == 'None' else size}: {count}"
            for size, count in sorted(found["fewest_pieces"].items(), key=lambda item: size_order(item[0]))
        )
        lines.append(f"| {page['page']} | {found['words']} | {shape} |")
    return "\n".join(lines)


def a_family_table(summary: dict) -> str:
    lines = [
        "| slovo | ZL, text odstavců | ZL, všechny lokusy | na stránkách katalogu | celá položka na kole | nejlevnější rozklad | kusů | řezů `a` | nejméně kusů bez řezu `a` |",
        "|---|---:|---:|---:|---|---|---:|---:|---:|",
    ]
    for row in summary["a_family"]:
        whole = ", ".join(f"`{place}`" for place in row["whole_items"]) or "ne"
        cheapest = f"`{row['cheapest']}` ({row['cheapest_kinds']})" if row["cheapest"] else "nejde"
        without = row["fewest_pieces_without_a_cut"] if row["fewest_pieces_without_a_cut"] is not None else "nejde"
        lines.append(
            f"| `{row['form']}` | {number(row['zl_paragraphs'])} | {number(row['zl_every_locus'])} | {row['catalog_pages']} | {cell(whole)} | {cell(cheapest)} | {row['fewest_pieces']} | {row['cheapest_a_cuts']} | {without} |"
        )
    lines += [
        "",
        "Druhy kusů: w = stojí někde jako celá položka, c = jen jako řez položky, a = jen jako řez uvnitř znaku rodiny `a`.",
    ]
    return "\n".join(lines)


def a_family_signs_table(summary: dict) -> str:
    lines = ["| znak rodiny `a` | položky prstenců 1 až 4, kde stojí |", "|---|---|"]
    for row in summary["wheel"]["a_family_signs"]:
        lines.append(f"| `{row['sign']}` | {cell(', '.join(row['items']))} |")
    return "\n".join(lines)


def largest_table(summary: dict) -> str:
    lines = ["| stránka | lokus | slovo | variant | rozkladů |", "|---|---|---|---:|---:|"]
    for page in summary["pages"]:
        for word in page["largest"][:3]:
            lines.append(
                f"| {page['page']} | {word['locus']} | `{word['written']}` | {word['variants']} | {number(word['decompositions'])} |"
            )
    return "\n".join(lines)


def size_order(size: str) -> tuple[bool, int]:
    return (size == "None", 0 if size == "None" else int(size))


def number(value: int) -> str:
    return f"{value:,}".replace(",", " ")


TABLES = {
    "stranky": pages_table,
    "kusy": fewest_table,
    "nerozlozena": undecomposable_table,
    "q": q_table,
    "rodina_a": a_family_table,
    "znaky_a": a_family_signs_table,
    "nejvic": largest_table,
}
