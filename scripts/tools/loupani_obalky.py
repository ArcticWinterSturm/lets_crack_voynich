"""
The page remotefox/loupani_obalky.md (RemoteFox 8 Nov 2026: "chci do remotefox/ novy .md ktery bude nazvany "loupani
obalky" ... vytvor na to loupani_obalky_teorie.toml a loupani_obalky_todo.toml, ze kterych budou generovany veci v tom
.md"), written from its two registers; nobody edits the page by hand.

Registers  remotefox/loupani_obalky_teorie.toml: [stranka] (the title and the prose of the page, his words as
           [[stranka.jeho]]) and [[teorie]] (one theory or observation of the last layer: who it is from, its state,
           what it says, what it stands on, his words, the agents' reading, pictures); remotefox/
           loupani_obalky_todo.toml: [[ukol]] (what is checked next, for which theory, by whom, its state). The fields
           are listed at the top of each file.
Pictures   (RemoteFox: "kreslici script by se mel asi volat pres ty inline code blocky a generovat obrazek pro
           vlozeni. kdyz se to updatuje, tak at se updatuji i obrazky") every fenced block ```kolo``` in any text of
           the registers is a setting of figures/thread_word_figure.py (keys there); it is drawn into images/loupani/
           and replaced by the picture. The name of a picture carries a digest of its block, of the code it is drawn
           by and of the reading layer of box.sources (provenance.fingerprint: the wheel's data is in it), so a changed
           block, drawing or wheel draws it anew; a picture of images/loupani/ that no block names any more is
           deleted. The page is written only when its text changes.

Run from the repo root: PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/tools/loupani_obalky.py
The site build (tools.site.cli.build, config.GENERATED_PAGES) runs it first.
"""

from __future__ import annotations

import re
import sys
import json
import hashlib
import logging
import tomllib
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

PAGE = Path("remotefox/loupani_obalky.md")
THEORIES = Path("remotefox/loupani_obalky_teorie.toml")
TASKS = Path("remotefox/loupani_obalky_todo.toml")
PICTURES = Path("images/loupani")
SCRIPTS = Path(__file__).resolve().parents[1]
DRAWN_FROM = (
    SCRIPTS / "figures" / "thread_word_figure.py",
    SCRIPTS / "box" / "wheel" / "thread.py",
    SCRIPTS / "box" / "wheel" / "envelope.py",
    SCRIPTS / "box" / "wheel" / "disc.py",
)
KOLO = re.compile(r"^```kolo[ \t]*\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
STATES = ("holds", "failed", "open", "proposed", "running")
THEORY_FIELDS = {"id", "nazev", "kdo", "stav", "tvrdi", "stoji_na", "jeho", "vyklad", "kolo"}
TASK_FIELDS = {"id", "co", "teorie", "kdo", "stav", "pozn"}
PAGE_FIELDS = {"nadpis", "uvod", "co_delame", "jeho", "kde_stojime", "jak_cist", "dal"}
QUOTE_FIELDS = {"cas", "kde", "text"}
DIGEST = 10

log = logging.getLogger("loupani_obalky")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--root", type=Path, default=SCRIPTS.parent, help="the repo root")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    done = generate(args.root)
    log.info("%s: %s; pictures %d (%d drawn now), %d stale deleted", PAGE, "written" if done.written else "unchanged", len(done.pictures), done.drawn, len(done.removed))


@dataclass
class Generated:
    """What one generation did: whether the page changed, its pictures, how many were drawn now, which were deleted."""

    written: bool = False
    pictures: list[Path] = field(default_factory=list)
    drawn: int = 0
    removed: list[Path] = field(default_factory=list)


def generate(root: Path) -> Generated:
    """Write the page and its pictures from the two registers under `root`; delete pictures no block names."""
    theories = tomllib.loads((root / THEORIES).read_text(encoding="utf-8"))
    tasks = tomllib.loads((root / TASKS).read_text(encoding="utf-8"))
    check_registers(theories, tasks)

    done = Generated()
    text = expand_pictures(render_page(theories, tasks), root, done)
    page = root / PAGE
    if not page.is_file() or page.read_text(encoding="utf-8") != text:
        page.write_text(text, encoding="utf-8")
        done.written = True

    kept = set(done.pictures)
    for picture in sorted((root / PICTURES).glob("*.png")):
        if picture.relative_to(root) not in kept:
            picture.unlink()
            done.removed.append(picture.relative_to(root))
    return done


def check_registers(theories: dict, tasks: dict) -> None:
    """Fail loud on a field the page does not know, a missing one, a state outside STATES, a task's unknown theory."""
    unknown = set(theories["stranka"]) - PAGE_FIELDS
    if unknown:
        raise ValueError(f"{THEORIES} [stranka]: unknown fields {sorted(unknown)}")
    for quote in theories["stranka"].get("jeho", []) + [q for t in theories["teorie"] for q in t.get("jeho", [])]:
        if set(quote) != QUOTE_FIELDS:
            raise ValueError(f"{THEORIES}: his words need exactly {sorted(QUOTE_FIELDS)}, got {sorted(quote)}")

    ids = set()
    for theory in theories["teorie"]:
        missing = {"id", "nazev", "kdo", "stav", "tvrdi"} - set(theory)
        unknown = set(theory) - THEORY_FIELDS
        if missing or unknown:
            raise ValueError(f"{THEORIES} {theory.get('id')}: missing {sorted(missing)}, unknown {sorted(unknown)}")
        if isinstance(theory["stav"], str) and theory["stav"] not in STATES:
            raise ValueError(f"{THEORIES} {theory['id']}: state {theory['stav']!r} not in {STATES} (states that differ by author go in a table)")
        ids.add(theory["id"])

    for task in tasks["ukol"]:
        missing = {"id", "co", "kdo", "stav"} - set(task)
        unknown = set(task) - TASK_FIELDS
        if missing or unknown:
            raise ValueError(f"{TASKS} {task.get('id')}: missing {sorted(missing)}, unknown {sorted(unknown)}")
        strangers = set(task.get("teorie", [])) - ids
        if strangers:
            raise ValueError(f"{TASKS} {task['id']}: unknown theories {sorted(strangers)}")


def render_page(theories: dict, tasks: dict) -> str:
    """The markdown of the page, the kolo blocks still in it."""
    page = theories["stranka"]
    lines = [
        f"# {page['nadpis']}",
        "",
        f"The page is generated from [`{THEORIES.name}`]({THEORIES.name}) and [`{TASKS.name}`]({TASKS.name}) by the script `scripts/tools/loupani_obalky.py` (the site build runs it too); the pictures are drawn by `scripts/figures/thread_word_figure.py` from the `kolo` blocks in those files. Only the toml is changed by hand.",
        "",
        page["uvod"].strip(),
        "",
        "## What we are doing",
        "",
        page["co_delame"].strip(),
        "",
    ]
    lines += [quoted(quote) for quote in page.get("jeho", [])]
    lines += ["## Where we stand", "", page["kde_stojime"].strip(), "", "## How to read the pictures", "", page["jak_cist"].strip(), ""]

    lines += ["## Theories and observations", "", "| | theory | whose | state |", "|---|---|---|---|"]
    lines += [f"| {t['id']} | {cell(t['nazev'])} | {cell(t['kdo'])} | {cell(state_text(t['stav']))} |" for t in theories["teorie"]]
    lines.append("")
    for theory in theories["teorie"]:
        lines += theory_section(theory)

    lines += ["## What is next", ""]
    if page.get("dal"):
        lines += [page["dal"].strip(), ""]
    lines += [task_line(task) for task in tasks["ukol"]]
    return "\n".join(lines).rstrip("\n") + "\n"


def quoted(quote: dict) -> str:
    return f"> !! (RemoteFox, {quote['cas']}, {quote['kde']}) \"{quote['text']}\"\n"


def cell(text: str) -> str:
    """Text for a cell of a markdown table: a | (as in the grouping 1|2|3|4) would split the cell."""
    return text.replace("|", "\\|")


def state_text(state: str | dict) -> str:
    """A state, or the states of the authors side by side when they differ (nothing is decided between them)."""
    if isinstance(state, str):
        return state
    return " · ".join(f"{who}: {what}" for who, what in state.items())


def theory_section(theory: dict) -> list[str]:
    lines = [
        f"### {theory['id']} · {theory['nazev']}",
        "",
        f"**Whose:** {theory['kdo']} · **state:** {state_text(theory['stav'])}",
        "",
        f"**Claims:** {theory['tvrdi'].strip()}",
        "",
    ]
    if theory.get("stoji_na"):
        lines += ["**Stands on:** " + ", ".join(f"`{ground}`" for ground in theory["stoji_na"]), ""]
    lines += [quoted(quote) for quote in theory.get("jeho", [])]
    for who, reading in theory.get("vyklad", {}).items():
        lines += [f"**Interpretation ({who}):** {reading.strip()}", ""]
    if theory.get("kolo"):
        lines += [theory["kolo"].strip(), ""]
    return lines


def task_line(task: dict) -> str:
    theories = f" · for {', '.join(task['teorie'])}" if task.get("teorie") else ""
    note = f" {task['pozn'].strip()}" if task.get("pozn") else ""
    return f"- **{task['id']} · {task['co'].strip()}**{theories} · who: {task['kdo']} · state: {task['stav']}.{note}"


def expand_pictures(text: str, root: Path, done: Generated) -> str:
    """Every kolo block drawn (unless its picture is there already) and replaced by the picture and its caption."""
    from figures import thread_word_figure as figure

    code = code_digest()

    def picture(match: re.Match) -> str:
        body = match.group(1)
        setting = figure.Setting.parse(tomllib.loads(body))
        digest = hashlib.sha256((code + body).encode()).hexdigest()[:DIGEST]
        name = PICTURES / f"{slug(setting.name or '_'.join(setting.words))}_{digest}.png"
        if not (root / name).is_file():
            solution = figure.solve(setting)
            log.info("drawing %s: %s", name, solution.describe().split("\n")[0])
            figure.draw(solution, root / name)
            done.drawn += 1
        done.pictures.append(name)
        caption = setting.caption or setting.text
        return f"![{caption}](../{name.as_posix()})\n\n*{caption}*"

    return KOLO.sub(picture, text)


def code_digest() -> str:
    """sha256 over the code that draws a picture and the reading layer of box.sources (the wheel's data is in it)."""
    from box.sources import provenance

    digest = hashlib.sha256()
    for path in DRAWN_FROM:
        digest.update(path.read_bytes())
    digest.update(json.dumps(provenance.fingerprint(), sort_keys=True, default=str).encode())
    return digest.hexdigest()


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_") or "kolo"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        log.error("%s", error)
        sys.exit(1)
