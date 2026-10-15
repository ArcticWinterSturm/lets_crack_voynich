"""
Pictures for the two pages about the breaker, remotefox/remotefox_bruteforcer.md (what it measures) and
remotefox/lamac_design.md (how it runs), for a reader who has never seen the system:

  architektura.svg     the breaker as icons: the seven machines with their cores at the bottom, rfox_api with its three
                       stores (the queue, kv, the metrics) in the middle, Claude, the control plane and the results on
                       the Pi above, the overview page and the storage of the bootstrap at the side (d2; icons from
                       https://icons.terrastruct.com, kept in images/lamac/icons/ and embedded into the SVG)
  zivot_ulohy.svg      the life of one job: message -> taken -> running (checkpoint, status) -> finished -> collected
                       -> written up -> put aside, and the ways back into the queue (d2)
  tri_rodiny.svg       the three families of the breaker: the sieve, the wheel breaker, the cores (d2)
  sito_miry.png        the sieve's scale: measures of 36 inside the manuscript's range for the manuscript, the planted
                       cipher and the best wheel programs, each against its own null (numbers of docs/EXPERIMENTY.md I122)
  kontrola_oprava.png  the wheel breaker's control before and after the fix of 15 Oct 2026: bits at the end of the
                       annealing against the planted key, and letters of the key given back per seed (before: the log
                       of 15 Oct 14:20; after: the control pieces in data/checkpoints/)
  kusy_teorie.png      one theory run cut into pieces (8 phases x 4 seeds) and the verdict assembled from the best seed
                       of every phase, as lamac_prehled.piece_verdict does it (data/checkpoints/teorie_<run>_*.json)

The d2 diagrams need the d2 binary (https://d2lang.com) on the PATH or in ~/.local/bin.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_system_figures.py > lamac_system_figures_run.txt
"""

from __future__ import annotations

import re
import sh
import json
import shutil
import tempfile
import matplotlib.pyplot as plt
from pathlib import Path
from dataclasses import dataclass
from lamac_prehled import piece_verdict
from matplotlib.ticker import FuncFormatter

OUT = Path("../images/lamac")
ICONS = OUT / "icons"
CHECKPOINTS = Path("checkpoints")
PIECES_RUN = "o2_v13_page_s6_ofr"
CONTROL_RUNS = (
    "o2_v1_page_s6_ofr",
    "o2_v13_page_s6_ofr",
    "o2_v13_pageline_s6_ofr",
    "o2_v13_page_s6_latin",
)
PHASES = (
    "kontrola:single",
    "kontrola:states",
    "kontrola:null0",
    "rukopis:single",
    "rukopis:states",
    "rukopis:null0",
    "rukopis:null1",
    "rukopis:null2",
)
SEEDS = (0, 1, 2, 3)

BLUE = "#4C6A92"
SAGE = "#5B8C6F"
SAND = "#B08940"
GREY = "#5F6B7A"
LIGHT = "#E8EEF6"
INK = "#1F2A37"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    set_style()

    for name, source in (
        ("architektura", ARCHITECTURE),
        ("zivot_ulohy", JOB_LIFE),
        ("tri_rodiny", FAMILIES),
    ):
        source = source.replace("@icons/", f"{ICONS.resolve()}/")
        render_d2(D2_HEAD + source, OUT / f"{name}.svg")
        print(f"{name}.svg")

    draw_sieve(OUT / "sito_miry.png")
    draw_control_fix(OUT / "kontrola_oprava.png")
    draw_pieces(PIECES_RUN, OUT / "kusy_teorie.png")


def set_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": GREY,
            "axes.labelcolor": INK,
            "xtick.color": GREY,
            "ytick.color": INK,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.dpi": 150,
        }
    )


def render_d2(source: str, target: Path) -> None:
    binary = shutil.which("d2") or str(Path.home() / ".local/bin/d2")
    if not Path(binary).is_file():
        raise ValueError(
            "d2 not found: install it from https://d2lang.com into ~/.local/bin"
        )

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / f"{target.stem}.d2"
        path.write_text(source, encoding="utf-8")
        sh.Command(binary)(
            "--layout", "elk", "--pad", "24", str(path), str(target), _tty_out=False
        )
    target.chmod(0o644)


def draw_sieve(target: Path) -> None:
    """
    The scale of the sieve: how many of the 36 measures fall inside the manuscript's range, for the program and for
    its own null (the same program on the wheel with the ring texts shuffled). Numbers of docs/EXPERIMENTY.md I122
    (first list of programs, 15 Oct 2026).
    """
    rows = [
        SieveRow("rukopis sám", 36, None),
        SieveRow(
            "zasazená šifra k2 below proj_below\n(integrační test, náš vlastní text)",
            27,
            16,
        ),
        SieveRow("nejlepší program, řezy 2/3 + 1/2", 11, 2),
        SieveRow("nejlepší program, řezy 2/3 + 3/4", 11, 2),
        SieveRow("nejlepší program, řez 2/3", 7, 0),
        SieveRow("prostá záměna písmen", 5, None),
    ]
    fig, ax = plt.subplots(figsize=(8.6, 3.9))
    for y, row in enumerate(reversed(rows)):
        colour = (
            GREY
            if row.null is None
            else (SAGE if row.label.startswith("zasazená") else BLUE)
        )
        if row.null is not None:
            ax.plot(
                [row.null, row.inside],
                [y, y],
                color=colour,
                lw=2.2,
                alpha=0.6,
                zorder=1,
            )
            ax.scatter(
                [row.null],
                [y],
                s=70,
                facecolor="white",
                edgecolor=colour,
                lw=1.8,
                zorder=2,
            )
            ax.annotate(
                f"+{row.inside - row.null}",
                (row.inside, y),
                xytext=(8, -4),
                textcoords="offset points",
                color=colour,
                fontsize=9,
            )
        ax.scatter([row.inside], [y], s=70, color=colour, zorder=3)
        print(
            f"sieve  {row.label.splitlines()[0]:<40} inside {row.inside:2d}  null {row.null}"
        )

    ax.set_yticks(range(len(rows)), [row.label for row in reversed(rows)])
    ax.set_xlim(-1, 38)
    ax.set_xticks([0, 6, 12, 18, 24, 30, 36])
    ax.axvline(36, color=GREY, lw=0.8, ls=":")
    ax.set_xlabel("měr v rozpětí rukopisu (z 36)")
    ax.scatter([], [], s=50, color=BLUE, label="program")
    ax.scatter(
        [],
        [],
        s=50,
        facecolor="white",
        edgecolor=BLUE,
        label="jeho nula (prstence zamíchané)",
    )
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    ax.set_title(
        "Síto: 36 měr, každý program proti své nule", loc="left", fontsize=11, color=INK
    )
    save(fig, target)


def draw_control_fix(target: Path) -> None:
    """
    The control of the wheel breaker (a held-out French text enciphered by the theory machine with a planted key)
    before and after the fix of 15 Oct 2026. Before: docs/log.md, 15. 10. 14:20 (control o2_v1_page_s6_ofr, 75 000
    moves unless said). After: the control pieces of the four theory runs in data/checkpoints/.
    """
    before = [
        ("zahazování jak bylo", 3.825, 2),
        ("zahazování vypnuté", 3.993, 0),
        ("cena zahození 2×", 4.256, 1),
        ("cena zahození 4×", 3.952, 0),
        ("jiný seed", 3.721, 2),
        ("300 000 tahů", 3.792, 2),
    ]
    planted, clean = 3.129, control_floor(CONTROL_RUNS[0])
    after = {run: control_pieces(run) for run in CONTROL_RUNS}

    fig, (left, right) = plt.subplots(
        1, 2, figsize=(10.4, 4.2), gridspec_kw={"width_ratios": [1.25, 1]}
    )
    labels = [label for label, _, _ in before] + ["po opravě (nejlepší seed)"]
    bits = [b for _, b, _ in before] + [min(p.bits for p in after[CONTROL_RUNS[0]])]
    colours = [SAND] * len(before) + [BLUE]
    ys = list(range(len(labels)))[::-1]
    left.barh(ys, [b - 2.9 for b in bits], left=2.9, color=colours, height=0.6)
    for y, b in zip(ys, bits):
        left.text(b + 0.02, y, decimal(b, 2), va="center", fontsize=9, color=INK)
    left.axvline(planted, color=SAGE, lw=1.6)
    left.axvline(clean, color=GREY, lw=1.2, ls="--")
    left.text(
        planted + 0.02,
        len(labels) - 0.35,
        f"zasazený klíč {decimal(planted, 2)}",
        color=SAGE,
        fontsize=8.5,
    )
    left.text(
        clean - 0.02,
        len(labels) - 0.35,
        f"čistý text {decimal(clean, 2)}",
        color=GREY,
        fontsize=8.5,
        ha="right",
    )
    left.set_yticks(ys, labels)
    left.set_xlim(2.9, 4.45)
    left.set_ylim(-0.6, len(labels) + 0.1)
    left.xaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(v, 1)))
    left.set_xlabel("bity na kus na konci žíhání (méně = blíž jazyku)")
    left.set_title(
        "Kontrola o2_v1_page, francouzština", loc="left", fontsize=11, color=INK
    )

    columns = [("před opravou\n(v1_page)", [back for _, _, back in before], SAND)]
    for run in CONTROL_RUNS:
        name = run.removeprefix("o2_").replace("_s6_", " ")
        columns.append((name.replace(" ", "\n"), [p.letters for p in after[run]], BLUE))
    for x, (name, values, colour) in enumerate(columns):
        jitter = [x + 0.08 * (i - (len(values) - 1) / 2) for i in range(len(values))]
        right.scatter(jitter, values, s=36, color=colour, alpha=0.85, zorder=2)
        print(f"control  {name.replace(chr(10), ' '):<28} letters back {values}")
    right.axhline(17, color=GREY, lw=0.8, ls=":")
    right.set_xticks(
        range(len(columns)),
        [name.replace("\n", " ") for name, _, _ in columns],
        fontsize=8.5,
        rotation=25,
        ha="right",
    )
    right.set_ylim(-1, 18.5)
    right.set_yticks([0, 5, 10, 15, 17])
    right.set_ylabel("písmen klíče vráceno (z 17)")
    right.set_title(
        "Vrácený klíč, každý bod = jeden seed", loc="left", fontsize=11, color=INK
    )
    fig.tight_layout(w_pad=3)
    print(
        f"control  planted {planted}  clean text {clean:.3f}  after best {bits[-1]:.3f}"
    )
    save(fig, target)


def draw_pieces(run: str, target: Path) -> None:
    """
    One theory run cut into its 8 phases x 4 seeds, each a job of its own; the best seed of every phase is framed,
    and the verdict on the right is lamac_prehled.piece_verdict over those best seeds.
    """
    cells = {(p.phase, p.seed): p for p in read_pieces(run)}
    best = {}
    for phase in PHASES:
        candidates = [cells[(phase, s)] for s in SEEDS if (phase, s) in cells]
        if candidates:
            best[phase] = min(candidates, key=lambda p: p.bits)

    fig, ax = plt.subplots(figsize=(10.4, 4.3))
    for row, phase in enumerate(PHASES):
        y = len(PHASES) - 1 - row
        for seed in SEEDS:
            piece = cells.get((phase, seed))
            framed = piece is not None and best.get(phase) is piece
            face = LIGHT if piece is not None else "#F3F4F6"
            ax.add_patch(
                plt.Rectangle(
                    (seed + 0.06, y + 0.08),
                    0.88,
                    0.84,
                    facecolor=face,
                    edgecolor=BLUE if framed else "white",
                    lw=2 if framed else 0,
                )
            )
            text = decimal(piece.bits, 2) if piece is not None else "běží"
            ax.text(
                seed + 0.5,
                y + 0.5,
                text,
                ha="center",
                va="center",
                fontsize=9,
                color=INK if piece else GREY,
                weight="bold" if framed else "normal",
            )
    ax.set_xlim(0, 4)
    ax.set_ylim(0, len(PHASES))
    ax.set_xticks([s + 0.5 for s in SEEDS], [f"seed {s}" for s in SEEDS])
    ax.set_yticks(
        [len(PHASES) - 0.5 - i for i in range(len(PHASES))],
        [PHASE_NAMES[p] for p in PHASES],
    )
    ax.tick_params(length=0)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_title(
        f"Jeden běh teorie ({run}) po kusech: 8 fází × 4 seedy, z fáze platí nejlepší seed",
        loc="left",
        fontsize=11,
        color=INK,
    )

    group = {
        "bits": {phase: p.bits for phase, p in best.items()},
        "key_back": (
            best["kontrola:states"].key_back if "kontrola:states" in best else {}
        ),
        "floor": next(iter(cells.values())).floor,
    }
    verdicts = [
        piece_verdict(part, group, list(PHASES)) for part in ("kontrola", "rukopis")
    ]
    for verdict in verdicts:
        print(f"pieces  {run}  {verdict}")
    words = [czech_verdict(v) for v in verdicts]
    fig.text(0.70, 0.62, words[0], fontsize=9.5, color=SAGE, va="top", linespacing=1.5)
    fig.text(0.70, 0.30, words[1], fontsize=9.5, color=BLUE, va="top", linespacing=1.5)
    fig.subplots_adjust(left=0.2, right=0.66, top=0.88, bottom=0.1)
    save(fig, target)


def read_pieces(run: str) -> list[Piece]:
    pattern = re.compile(
        rf"^teorie_{re.escape(run)}_(?P<part>kontrola|rukopis)-(?P<phase>\w+?)_s(?P<seed>\d+)\.json$"
    )
    pieces = []
    for path in sorted(CHECKPOINTS.rglob(f"teorie_{run}_*.json")):
        m = pattern.match(path.name)
        if not m:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        phase = f"{m['part']}:{m['phase']}"
        done = data.get("done", {}).get(phase)
        if not isinstance(done, dict) or "bits" not in done:
            continue
        pieces.append(
            Piece(
                phase,
                int(m["seed"]),
                done["bits"],
                done.get("key_back") or {},
                data.get("floor"),
            )
        )

    return pieces


def control_pieces(run: str) -> list[Piece]:
    return [p for p in read_pieces(run) if p.phase == "kontrola:states"]


def control_floor(run: str) -> float:
    return next(p.floor for p in read_pieces(run) if p.floor is not None)


def czech_verdict(verdict: str) -> str:
    """Turn the overview's verdict line into three short Czech lines with decimal commas."""
    part, rest = verdict.split(": ", 1)
    numbers, _, outcome = rest.partition(" → ")
    numbers = re.sub(r"(\d)\.(\d)", r"\1,\2", numbers).replace(" / ", "\n")
    head = "kontrola (zasazená šifra)" if part == "kontrola" else "rukopis"
    return f"{head}\n{numbers}\n→ {outcome}"


def decimal(value: float, places: int) -> str:
    return f"{value:.{places}f}".replace(".", ",")


def save(fig: plt.Figure, target: Path) -> None:
    fig.savefig(target, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(target.name)


PHASE_NAMES = {
    "kontrola:single": "kontrola: jeden klíč bez kola",
    "kontrola:states": "kontrola: kolo s otočením",
    "kontrola:null0": "kontrola: přeházené kolo",
    "rukopis:single": "rukopis: jeden klíč bez kola",
    "rukopis:states": "rukopis: kolo s otočením",
    "rukopis:null0": "rukopis: přeházené kolo 1",
    "rukopis:null1": "rukopis: přeházené kolo 2",
    "rukopis:null2": "rukopis: přeházené kolo 3",
}

D2_HEAD = """
direction: right
classes: {
  machine: {style: {fill: "#E8EEF6"; stroke: "#4C6A92"; border-radius: 8; font-color: "#1F2A37"; font-size: 15; bold: false}}
  store: {style: {fill: "#F6EEDC"; stroke: "#B08940"; border-radius: 8; font-color: "#1F2A37"; font-size: 15; bold: false}}
  pi: {style: {fill: "#E6F1EA"; stroke: "#5B8C6F"; border-radius: 8; font-color: "#1F2A37"; font-size: 15; bold: false}}
  side: {style: {fill: "#F3F4F6"; stroke: "#9AA5B1"; border-radius: 8; font-color: "#1F2A37"; font-size: 14; bold: false}}
  group: {style: {fill: "#FBFBFC"; stroke: "#9AA5B1"; border-radius: 12; font-color: "#1F2A37"; font-size: 18; bold: true}}
  flow: {style: {stroke: "#5F6B7A"; stroke-width: 2; font-size: 13; font-color: "#374151"}}
  back: {style: {stroke: "#B08940"; stroke-width: 2; stroke-dash: 4; font-size: 13; font-color: "#7A5C22"}}
}
"""

ARCHITECTURE = """
direction: down
classes: {
  icon: {shape: image; width: 56; height: 56; style: {font-size: 14; font-color: "#1F2A37"}}
  big: {shape: image; width: 64; height: 64; style: {font-size: 15; font-color: "#1F2A37"}}
  area: {style: {fill: "#F6F8FB"; stroke: "#9AA5B1"; stroke-dash: 3; border-radius: 14; font-color: "#1F2A37"; font-size: 17; bold: true}}
}

pi: "Pi (rpi5)" {
  class: area
  claude: "Claude\\nhodinová kontrola" {class: big; icon: @icons/robot.svg}
  ctl: "řídicí rovina\\nlamac_api.py" {class: big; icon: @icons/terminal.svg}
  data: "data/checkpoints/" {class: big; icon: @icons/folder.svg}
  pages: "zápisy, stránky" {class: big; icon: @icons/notepad.svg}
}

api: "rfox_api" {
  class: area
  icon: @icons/cloud.svg
  queue: "fronta voynich_lamac\\ntémata · v letu\\nvýsledky · pády" {class: big; icon: @icons/queue.svg}
  kv: "kv\\nbalík kódu · stroje · pauza\\nrozkazy · checkpointy" {class: big; icon: @icons/database.svg}
  metrics: "metriky\\njádro-čas · fronta v čase" {class: big; icon: @icons/chart.svg}
}

dash: "přehled\\nlamac_dashboard.py\\n(na Pi)" {class: big; icon: @icons/browser.svg}

storage: "storage\\nbootstrap · datový balík" {class: icon; icon: @icons/box.svg}

pool: "Stroje: 53 jader, na každém jedna služba voynich-lamac-queue" {
  class: area
  grid-columns: 7
  grid-gap: 28
  rfoxstaging: "rfoxstaging\\n14" {class: icon; icon: @icons/server.svg}
  t14: "t14\\n13" {class: icon; icon: @icons/laptop.svg}
  rfoxplayground: "rfoxplayground\\n8" {class: icon; icon: @icons/server.svg}
  vps: "vps\\n7" {class: icon; icon: @icons/server.svg}
  jirkavpsfree: "jirkavpsfree\\n6" {class: icon; icon: @icons/server.svg}
  rpi5: "rpi5\\n3" {class: icon; icon: @icons/server.svg}
  shoggden: "shoggden\\n2" {class: icon; icon: @icons/server.svg}
}

pi.claude -> pi.ctl: "ovládá" {class: flow}
pi.ctl -> api.queue: "add" {class: flow}
pi.ctl -> api.kv: "rozkazy:\\ndeploy · pause · nice\\nslots · drain" {class: flow}
pi.data <- api.queue: "collect-results" {class: back}
pi.data -> pi.pages: "Claude ověří\\na zapíše" {class: flow}
dash <-> api.metrics: "čte API co 30 s,\\npíše frontu v čase" {class: flow}
api.queue <-> pool: "úloha / hotovo · pád" {class: flow}
api.kv <-> pool: "rozkaz · kód / checkpoint · tep" {class: flow}
api.metrics <- pool: "jádro-čas" {class: back}
storage -> pool: "připojení stroje" {class: flow}
"""

JOB_LIFE = """
q: "Ve frontě\\nzpráva = řádek úlohy + téma" {class: store}
taken: "Vzatá\\nzáznam v letu: stroj, PID\\ntep každou minutu" {class: machine}
run: "Běží\\ncheckpoint do store\\nnejvýš jednou za minutu\\nstav pro přehled" {class: machine}
done: "Hotovo\\nzpráva do fronty výsledků,\\nmísto bere další úloha" {class: machine}
collected: "Vyzvednutá\\ncollect-results: checkpoint\\ndo data/checkpoints/, pak ack" {class: pi}
written: "Zapsaná\\nvýpis ověřen;\\nEXPERIMENTY, FAKTA, ZMENY" {class: pi}
aside: "Odložená\\n--put-aside: do zpracovano/,\\naž pak smazat ze store" {class: pi}
q -> taken: "runner vezme" {class: flow}
taken -> run {class: flow}
run -> done {class: flow}
done -> collected {class: flow}
collected -> written {class: flow}
written -> aside {class: flow}
stopped: "Zastavená\\ndrain, pause, deploy,\\nčeká vyšší téma" {class: side}
dead: "Stroj zmizel\\ntep nepřišel 15 minut" {class: side}
lost: "Záznam v letu ztracen" {class: side}
crash: "Pád\\ntraceback do fronty pádů" {class: side}
fix: "Oprava kódu" {class: side}
run -> stopped {class: flow}
run -> dead {class: flow}
run -> lost {class: flow}
run -> crash {class: flow}
crash -> fix {class: flow}
again: "Zpět ve frontě\\nvezme ji kterýkoli stroj\\na pokračuje z checkpointu" {class: store}
stopped -> again: "checkpoint uložen, zpráva zpět" {class: back}
dead -> again: "vrátí kterýkoli runner" {class: back}
lost -> again: "zpráva se vrátí sama po 48 h" {class: back}
fix -> again: "dlq-retry" {class: back}
"""

FAMILIES = """
grid-columns: 3
grid-gap: 40
sito: "Síto (lamac_sito.py)\\nkterý program kola dělá voynichštinu?" {
  class: group
  direction: down
  a: "francouzský text, 3 000 slov" {class: machine}
  b: "zašifrovat programem kola\\nřezy 2/3, 2/3 + 1/2, 2/3 + 3/4" {class: machine}
  c: "brána počtů: druhy koncovek a rámů\\nvíc než 2× rukopis = ven" {class: machine}
  d: "36 měr v rozpětí rukopisu\\n+ podíl slov knihy" {class: machine}
  k: "kontrola: zasazená šifra\\nmusí vyjít první" {class: store}
  e: "verdikt = odstup od nuly\\nnula: texty prstenců zamíchané" {class: pi}
  a -> b -> c -> d -> k -> e {class: flow}
}
kolo: "Lamač kola (lamac_teorie.py, lamac_hruba.py)\\nčte některý postup rukopis jako jazyk?" {
  class: group
  direction: down
  a: "rukopis rozřezaný na kusy kola\\n6 stránek, ruce 2 a 3" {class: machine}
  b: "žíhání: otočení kola\\na klíč položka → písmeno" {class: machine}
  c: "bity na kus\\ntrigramy jazyka" {class: machine}
  d: "kontrola: zasazená šifra\\nmusí vrátit ≥ 60 % otočení" {class: store}
  e: "verdikt = zisk nad nulou\\nze stejného kódu (přeházené kolo)" {class: pi}
  a -> b -> c -> d -> e {class: flow}
}
jadra: "Jádra (lamac_jadro.py)\\nje jádro slova písmeno nebo slabika?" {
  class: group
  direction: down
  a: "slovo bez rámu = jádro\\ncelé ruce 2 a 3" {class: machine}
  b: "žíhání: klíč jádro →\\npísmeno, nebo 1 až 3 písmena" {class: machine}
  c: "bity na slovo\\ntrigramy jazyka" {class: machine}
  d: "kontrola: zasazený text\\nmusí vrátit ≥ 30 % jader" {class: store}
  e: "verdikt = zisk ≥ 0,10\\nnad zpřeházenými jádry" {class: pi}
  a -> b -> c -> d -> e {class: flow}
}
"""


@dataclass
class SieveRow:
    label: str
    inside: int
    null: int | None


@dataclass
class Piece:
    phase: str
    seed: int
    bits: float
    key_back: dict
    floor: float | None

    @property
    def letters(self) -> int:
        return self.key_back.get("letters_right", 0)


if __name__ == "__main__":
    main()
