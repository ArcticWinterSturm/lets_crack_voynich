"""
Two beats and two pointers (beat_common) on the spot: lines word by word (the beat, the setting, what a word is
copied from or why it cannot be), the numbers of the outside reader's own probe under a null that searches as the
wheel does, what a step at a bench costs, the pair "a word on -y, then a word on q-", and what the written words
read back as. A description, no verdict on a reading.

Question  lines    f57r.3-6, f66r.50-56 and f88v.15-16 word by word under VIEWS, every stretch at its best setting.
          reader   f57r.1-5 (41 words): the most words one setting writes, and the most a start and a step at the
                   benches write, on the drawn wheel and on DRAWS wheels of every null, each with its own search;
                   the reader's own pair (turn 4, step 66); f66r.54-56 at turn 65.
          plain    the same stretch without the window beat, as the reader's probe had it: the tables of two_discs
                   alone (PLAIN: a nest of two items each way; the row cut, the cut by the sign under the spoke,
                   a whole item of ring 1 and a whole item of the inner disc; a bench left out of its word), the
                   static count and the count with a searched start and step, against the same nulls. The probe
                   itself is not in the repo; this is the nearest shape that gives its static 14 of 41.
          steps    the learning pages: words written by the step of the bench, 0 to 67.
          seam     hand 2: how often a word on q- follows a word on -y, by the class of the word before.
          tokens   the held-out pages: of the words written, how many read back as one symbol, and the symbols.
Null      reader: beat_common wheel nulls and `benches`, DRAWS draws, the search of the drawn wheel.
Control   none of its own (test_beat_common.py).
Merged    nothing.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-08_slozeni"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_show.py lines > results/2026-12-08_two_beats_two_pointers/show_lines_run.txt
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_show.py reader > results/2026-12-08_two_beats_two_pointers/show_reader_run.txt
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_show.py plain > results/2026-12-08_two_beats_two_pointers/show_plain_run.txt
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-08_slozeni/beat_show.py steps seam tokens > results/2026-12-08_two_beats_two_pointers/show_rest_run.txt
"""

from __future__ import annotations

import sys
import math
import argparse
import collections

import numpy as np

import beat_common as common
from box.wheel import two_discs
from box.wheel import two_beats

QOKAR = two_beats.QOKAR_SPOKE
SHOWN = (("f57r", 3, 6), ("f66r", 50, 56), ("f88v", 15, 16))
VIEWS = {
    "the composition, window on the spoke of qokar, free order": common.Axes(anchor=QOKAR, first=True),
    "the same, the beats take turns (the better start of a line)": common.Axes(
        anchor=QOKAR, first=True, order="searched"
    ),
    "the same, free order, window of 3 items and whole items of ring 1": common.Axes(
        anchor=QOKAR, first=True, width=3, whole=True
    ),
}
READER = {
    f"anchor {QOKAR} width 1": common.Axes(anchor=QOKAR, first=True),
    f"anchor {QOKAR} width 3 whole": common.Axes(anchor=QOKAR, first=True, width=3, whole=True),
    "anchor 0 width 1": common.Axes(anchor=0, first=True),
}
READER_NULLS = ("matched", "slip", "ring", "inner matched", "inner slip")
READERS_TURN, READERS_STEP = 4, 66
QOR_TURN = 65
ROW_SIGNS = two_discs.Discs.drawn().row
BEAT_NAMES = {two_beats.OUTER: "outer", two_beats.WINDOW: "window", None: "-"}
CLASS_NAMES = {common.CLASS_T: "T", common.CLASS_C: "C", common.CLASS_A: "A"}
FEW = 6
PLAIN_REACH = 2
PLAIN_SHAPES = (
    two_discs.Shape("head.row", "tail.row"),
    two_discs.Shape("head.without", "tail.with"),
    two_discs.Shape("whole", "none"),
    two_discs.Shape("none", "whole"),
)
PLAIN_NULLS = ("matched", "slip", "inner matched", "inner slip")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", nargs="+", choices=("lines", "reader", "plain", "steps", "seam", "tokens"))
    parser.add_argument("--draws", type=int, default=common.DRAWS)
    args = parser.parse_args()

    text = common.frame()
    discs = two_discs.Discs.drawn()
    maps = common.maps_of(discs, text.types)
    for what in args.what:
        if what == "lines":
            show_lines(text, discs, maps)
        elif what == "reader":
            show_reader(text, maps, args.draws)
        elif what == "plain":
            show_plain(text, args.draws)
        elif what == "steps":
            show_steps(text, maps)
        elif what == "seam":
            show_seam(text)
        else:
            show_tokens(text, discs, maps)


def place_name(place: int) -> str:
    return f"{ROW_SIGNS[place]} q{place // two_discs.LETTERS + 1}"


def copied_from(cipher: two_beats.Cipher, beat: int, word: str, setting: two_beats.Setting) -> list[str]:
    """How a beat writes a word under a setting, in words: the pieces and the items they are cut from."""
    if beat == two_beats.WINDOW:
        in_window = {
            (ring, off): "".join(cipher.discs.items(ring)[item]) for ring, off, item in cipher.shown(setting.turn)
        }
        return [
            f"{found.prefix or '(bare)'} + {word[len(found.prefix):]}<{in_window[(found.ring, found.off)]} r{found.ring}"
            for found in sorted(cipher.read(beat, word, setting))
        ]

    out = []
    skip = two_discs.Skip("o") if setting.skip else None
    standing = cipher.standing(setting.turn)
    for place in range(two_discs.PLACES):
        for written, above, below in standing.ways_at(place, cipher.shape, skip):
            if written == word:
                head = above.piece(cipher.shape.outer)
                out.append(
                    f"{head}<{''.join(above.signs)} + {written[len(head):]}<{''.join(below.signs)} r{below.ring} on {place_name(place)}"
                )
    return sorted(set(out))


def why_not(cipher: two_beats.Cipher, word: str, setting: two_beats.Setting, whole: frozenset[str]) -> str:
    """Why no beat writes a word here: where it could be written, if anywhere."""
    elsewhere = collections.defaultdict(list)
    for turn in range(two_discs.PLACES):
        for skip in (False, True):
            for beat in two_beats.BEATS:
                if cipher.read(beat, word, two_beats.Setting(turn, skip)):
                    elsewhere[(BEAT_NAMES[beat], skip)].append(turn)
    if elsewhere:
        return "not here; " + "; ".join(
            f"{beat}{' without o' if skip else ''} at turns {','.join(map(str, turns[:FEW]))}{'..' if len(turns) > FEW else ''}"
            for (beat, skip), turns in elsewhere.items()
        )

    tails = {prefix + piece for ring in two_discs.INNER_RINGS for item in cipher.discs.items(ring) for skip in (False, True) for piece in two_beats.tails(item, skip) for prefix in cipher.window.prefixes()}  # fmt: skip
    if word in tails:
        return "no turn lays its item in this window with this anchor's spoke"
    if word in whole:
        return "a whole item of ring 1 (axis `whole`)"
    return "in no table: no head of ring 1 with a piece under it and no tail of an inner item spell it"


def show_lines(text: common.Frame, discs: two_discs.Discs, maps: common.Maps) -> None:
    whole = frozenset("".join(item) for item in discs.items(two_discs.OUTER_RING))
    tutorial = text.select("tutorial")
    for name, axes in VIEWS.items():
        book = common.Book(axes.anchor, two_beats.Bench())
        cipher = two_beats.Cipher(discs, two_beats.Window(axes.anchor, axes.width, axes.third == "window"))
        body, found = common.read(text, maps, axes, book, tutorial)
        beats = common.looked(body, *maps.beats(book.anchor, axes))
        print(f"\n==== {name} ====\n     {axes}")
        for page, low, high in SHOWN:
            print()
            for line in np.unique(body.line_of):
                mine = np.flatnonzero(body.line_of == line)
                locus = text.locus[body.words[mine[0]]]
                if not locus.startswith(page + ".") or not low <= int(locus.split(".")[1]) <= high:
                    continue

                stretch = body.stretch_of[mine[0]]
                setting = two_beats.Setting(int(found.turn[stretch]), bool(found.skip[stretch]))
                classes = text.class_of_type[body.kind[mine]]
                start = line_start(body, beats, mine, setting, axes)
                order = two_beats.beats_along([True] * len(mine), start) if axes.order != "free" else [None] * len(mine)
                shown = [f"{''.join(discs.items(ring)[item])}" for ring, off, item in cipher.shown(setting.turn)]
                first = " | FIRST LINE of its paragraph" if text.first[body.words[mine[0]]] else ""
                print(
                    f"{locus} | stretch {text.stretch_names[text.stretch[body.words[mine[0]]]]} | turn {setting.turn} "
                    f"(dial on {place_name(setting.turn)}), o {'left out' if setting.skip else 'kept'} | window shows {' '.join(shown) or 'nothing'}"
                    f" | written {int(found.covered[mine].sum())} of {len(mine)}{first}"
                )
                for at, beat, kind in zip(mine, order, classes):
                    word = text.types[body.kind[at]]
                    written = text.written[body.words[at]]
                    as_read = "" if word == written else f" (read {word or 'nothing'})"
                    can = [
                        one
                        for one in two_beats.BEATS
                        if cipher.read(one, word, setting) or (one == two_beats.OUTER and axes.whole and word in whole)
                    ]
                    if found.covered[at]:
                        used = beat if beat is not None else can[0]
                        ways = copied_from(cipher, used, word, setting) or ["the whole item of ring 1"]
                        tale = f"{BEAT_NAMES[used]:6} | {ways[0]}" + (
                            f" (+{len(ways) - 1} more ways)" if len(ways) > 1 else ""
                        )
                    elif can:
                        tale = f"{'-':6} | the {BEAT_NAMES[can[0]]} beat writes it, but it is the turn of the {BEAT_NAMES[beat]} beat"
                    else:
                        tale = f"{'-':6} | {why_not(cipher, word, setting, whole)}"
                    print(f"    {written + as_read:28} {CLASS_NAMES[kind]} | {tale}")


def line_start(
    body: common.Body,
    beats: tuple[np.ndarray, np.ndarray],
    mine: np.ndarray,
    setting: two_beats.Setting,
    axes: common.Axes,
) -> int:
    """The beat a line starts with under the order of the axes at a setting (the better start; the outer beat on a tie)."""
    if axes.order == "given":
        return int(body.given[mine[0]])
    counts = []
    for start in two_beats.BEATS:
        order = np.array(two_beats.beats_along([True] * len(mine), start))
        counts.append(sum(bool(beats[beat][setting.turn, int(setting.skip), at]) for at, beat in zip(mine, order)))
    return int(counts[1] > counts[0])


def stretch_counts(
    text: common.Frame, maps: common.Maps, axes: common.Axes, mask: np.ndarray
) -> tuple[int, tuple[int, int, int], np.ndarray]:
    """
    Of the words of `mask` (one stretch): the most one setting writes; the most a start and a step at the benches
    write, with the turn of the start and the step; and [start turn] the words written with the reader's step.
    """
    body = common.body_of(text, mask, axes)
    beats = common.looked(body, *maps.beats(axes.anchor, axes))
    by_step = np.array(
        [
            common.written(body, beats, two_beats.Bench("step", (step,)), axes).sum(axis=2)
            for step in range(two_discs.PLACES)
        ]
    )
    static = int(by_step[0].max())
    step, turn, _ = np.unravel_index(by_step.argmax(), by_step.shape)
    return static, (int(by_step.max()), int(turn), int(step)), by_step[READERS_STEP]


def show_reader(text: common.Frame, maps: common.Maps, draws: int) -> None:
    first = text.stretch == text.stretch_names.index("f57r.1-5")
    qor = text.stretch == text.stretch_names.index("f66r.54-56 qor")
    print(
        f"== f57r.1-5: {int(first.sum())} words, {int((text.mark[first] > 0).sum())} with a bench; the first line counted =="
    )
    print("   static: the most words one setting writes; step: the most a start turn and one step at every bench write")
    print("   (68 turns by 68 steps by 2 settings of the skip searched on this one stretch, on every wheel alike)")
    wheels = {
        kind: [common.maps_of(common.wheel(kind, draw), text.types) for draw in range(draws)] for kind in READER_NULLS
    }
    print(f"   wheels of the nulls: {draws} draws each", file=sys.stderr)
    for name, axes in READER.items():
        static, (stepped, turn, step), readers = stretch_counts(text, maps, axes, first)
        print(
            f"\n  {name}: static {static}; with a step {stepped} (start turn {turn}, step {step}), gain {stepped - static:+d}"
        )
        print(
            f"    the reader's pair, turn {READERS_TURN} and step {READERS_STEP}: {int(readers[READERS_TURN].max())}; the best start with step {READERS_STEP}: {int(readers.max())}"
        )
        for kind in READER_NULLS:
            found = [stretch_counts(text, null, axes, first) for null in wheels[kind]]
            report(kind, static, stepped, found)
        marks = [stretch_counts(common.null_frame(text, "benches", draw), maps, axes, first) for draw in range(draws)]
        report("benches", static, stepped, marks)

    print(f"\n== f66r.54-56 (block qor): {int(qor.sum())} words; turn {QOR_TURN}, o kept ==")
    for name, axes in READER.items():
        body = common.body_of(text, qor, axes)
        found = common.written(body, common.looked(body, *maps.beats(axes.anchor, axes)), two_beats.Bench(), axes)
        at_turn = found[QOR_TURN, 0]
        sums = found.sum(axis=2)
        print(
            f"  {name}: {int(at_turn.sum())} of {len(body)}: {' '.join(text.written[word] for word in body.words[at_turn])}"
            f" | not written: {' '.join(text.written[word] for word in body.words[~at_turn])} | the best setting writes {int(sums.max())}"
        )
        nulls = [
            int(
                common.written(body, common.looked(body, *null.beats(axes.anchor, axes)), two_beats.Bench(), axes)
                .sum(axis=2)
                .max()
            )
            for null in wheels["inner slip"]
        ]
        print(f"      the best setting of `inner slip` wheels: mean {np.mean(nulls):.1f}, max {max(nulls)}")


def report(kind: str, static: int, stepped: int, found: list) -> None:
    statics = np.array([one[0] for one in found])
    steps = np.array([one[1][0] for one in found])
    gains = steps - statics
    print(
        f"    {kind:14} static {statics.mean():5.1f} (max {statics.max()}, drawn above {int((static > statics).sum())}/{len(found)})"
        f" | with a step {steps.mean():5.1f} (max {steps.max()}, above {int((stepped > steps).sum())}/{len(found)})"
        f" | gain {gains.mean():+5.1f} (max {gains.max():+d}, above {int((stepped - static > gains).sum())}/{len(found)})"
    )


def plain_written(discs: two_discs.Discs, words: list[str]) -> np.ndarray:
    """[turn][skip][word] whether a table of PLAIN_SHAPES writes the word with the inner disc at the turn."""
    out = np.zeros((two_discs.PLACES, 2, len(words)), dtype=bool)
    for turn in range(two_discs.PLACES):
        standing = discs.standing(turn, two_beats.DIAL, reach=PLAIN_REACH)
        for skip in (0, 1):
            known = set()
            for shape in PLAIN_SHAPES:
                known |= standing.table(shape, two_discs.Skip("o") if skip else None).vocabulary()
            out[turn, skip] = [word in known for word in words]
    return out


def plain_counts(found: np.ndarray, benches: np.ndarray) -> tuple[int, tuple[int, int, int], int]:
    """
    The most words one setting writes; the most a start and a step at the benches write, with the start and the
    step; and what the reader's own start and step write. `benches` counts the benches up to every word.
    """
    words = np.arange(found.shape[2])
    by_step = np.array(
        [
            [
                found[(turn + benches * step) % two_discs.PLACES, :, words].sum(axis=0).max()
                for turn in range(two_discs.PLACES)
            ]
            for step in range(two_discs.PLACES)
        ]
    )
    step, turn = np.unravel_index(by_step.argmax(), by_step.shape)
    return int(by_step[0].max()), (int(by_step.max()), int(turn), int(step)), int(by_step[READERS_STEP, READERS_TURN])


def show_plain(text: common.Frame, draws: int) -> None:
    mine = np.flatnonzero(text.stretch == text.stretch_names.index("f57r.1-5"))
    words = [text.types[text.kind[common.DROP][word]] for word in mine]
    benches = np.cumsum(text.mark[mine] > 0)
    drawn = plain_written(two_discs.Discs.drawn(), words)
    static, (stepped, turn, step), readers = plain_counts(drawn, benches)
    print(
        f"== f57r.1-5 without the window beat: two_discs alone, a nest of {PLAIN_REACH} items each way, {len(PLAIN_SHAPES)} shapes =="
    )
    print(
        f"  static {static} of {len(words)}; with a step {stepped} (start turn {turn}, step {step}), gain {stepped - static:+d}"
    )
    print(f"  the reader's pair, turn {READERS_TURN} and step {READERS_STEP}: {readers}")
    at_best = drawn[(turn + benches * step) % two_discs.PLACES, :, np.arange(len(words))]
    skip = int(at_best.sum(axis=0).argmax())
    print("  written with the step: " + " ".join(text.written[word] for word, on in zip(mine, at_best[:, skip]) if on))
    for kind in PLAIN_NULLS:
        report(
            kind,
            static,
            stepped,
            [plain_counts(plain_written(common.wheel(kind, draw), words), benches) for draw in range(draws)],
        )
    marks = []
    for draw in range(draws):
        moved = common.null_frame(text, "benches", draw)
        marks.append(plain_counts(drawn, np.cumsum(moved.mark[mine] > 0)))
    report("benches", static, stepped, marks)


def show_steps(text: common.Frame, maps: common.Maps) -> None:
    print(
        "\n== the learning pages: words written by the step of the bench (one for the book; every stretch its best start) =="
    )
    for name, axes in (
        ("learned anchor", common.Axes()),
        (f"anchor {QOKAR}", common.Axes(anchor=QOKAR)),
        ("learned anchor, beats take turns", common.Axes(order="searched")),
    ):
        anchor = common.learned_anchor(text, maps, ~text.held, axes)
        whole = common.body_of(text, ~text.held, axes)
        body = common.body_of(
            text, np.isin(np.arange(len(text.mark)), whole.words[whole.benched()]), common.dataclass_first(axes)
        )
        beats = common.looked(body, *maps.beats(anchor, axes))
        totals = np.array(
            [common.total(body, beats, two_beats.Bench("step", (step,)), axes) for step in range(two_discs.PLACES)]
        )
        others = np.argsort(-totals[1:])[:5] + 1
        print(
            f"  {name} (anchor {anchor}): {len(body.stretch_starts)} stretches with a bench, {len(body)} words, {int((body.mark > 0).sum())} of them with a bench"
        )
        print(
            f"    no step {totals[0]}; the best other steps: "
            + ", ".join(f"step {step}: {totals[step]}" for step in others)
            + f"; step {READERS_STEP}: {totals[READERS_STEP]}; mean over the 67 steps {totals[1:].mean():.1f}, least {totals[1:].min()}"
        )


def show_seam(text: common.Frame) -> None:
    print("\n== hand 2 (12 pages, l-words cut): a word on q- after a word on -y, pairs inside a line ==")
    mine = np.flatnonzero(text.select("hand 2"))
    words = [text.written[word] for word in mine]
    classes = text.classes(False)[mine]
    same_line = text.line[mine][1:] == text.line[mine][:-1]
    pairs = [(words[at], words[at + 1], classes[at]) for at in np.flatnonzero(same_line)]
    on_q = sum(after.startswith("q") for _, after, _ in pairs) / len(pairs)
    on_y = [pair for pair in pairs if pair[0].endswith("y")]
    both = sum(after.startswith("q") for _, after, _ in on_y)
    print(
        f"  pairs {len(pairs)}; after -y: {len(on_y)}; -y then q-: {both}, expected by the shares {len(on_y) * on_q:.1f} (ratio {both / (len(on_y) * on_q):.2f})"
    )
    print(f"  {'the word before':30} {'pairs':>6} {'then q-':>8} {'share':>6}")
    for name, chosen in (
        ("class C (ch / sh), on -y", lambda before, kind: kind == common.CLASS_C and before.endswith("y")),
        ("class C, not on -y", lambda before, kind: kind == common.CLASS_C and not before.endswith("y")),
        ("class T (tall sign), on -y", lambda before, kind: kind == common.CLASS_T and before.endswith("y")),
        ("class T, not on -y", lambda before, kind: kind == common.CLASS_T and not before.endswith("y")),
        ("class A (neither), on -y", lambda before, kind: kind == common.CLASS_A and before.endswith("y")),
        ("class A, not on -y", lambda before, kind: kind == common.CLASS_A and not before.endswith("y")),
    ):
        found = [after for before, after, kind in pairs if chosen(before, kind)]
        then = sum(after.startswith("q") for after in found)
        print(f"  {name:30} {len(found):6d} {then:8d} {then / max(1, len(found)):6.3f}")


def entropy(counts: collections.Counter) -> float:
    total = sum(counts.values())
    return -sum(count / total * math.log2(count / total) for count in counts.values()) if total else 0.0


def show_tokens(text: common.Frame, discs: two_discs.Discs, maps: common.Maps) -> None:
    print("\n== the held-out pages, every stretch at its best setting: what the written words read back as ==")
    for name, axes in (
        ("learned anchor, free order", common.Axes()),
        ("learned anchor, beats take turns", common.Axes(order="searched")),
        (f"anchor {QOKAR}, free order", common.Axes(anchor=QOKAR)),
    ):
        anchor = common.learned_anchor(text, maps, ~text.held, axes)
        cipher = two_beats.Cipher(discs, two_beats.Window(anchor, axes.width, axes.third == "window"))
        for unit in common.HANDS:
            body, found = common.read(
                text, maps, axes, common.Book(anchor, two_beats.Bench()), text.select(unit, held=True)
            )
            symbols = {beat: collections.Counter() for beat in two_beats.BEATS}
            counts = collections.Counter()
            for at in np.flatnonzero(found.covered):
                stretch = body.stretch_of[at]
                setting = two_beats.Setting(int(found.turn[stretch]), bool(found.skip[stretch]))
                word = text.types[body.kind[at]]
                read = {beat: cipher.read(beat, word, setting) for beat in two_beats.BEATS}
                if read[two_beats.OUTER] and read[two_beats.WINDOW]:
                    counts["both beats"] += 1
                for beat in two_beats.BEATS:
                    if read[beat]:
                        counts[f"{BEAT_NAMES[beat]}"] += 1
                        counts[f"{BEAT_NAMES[beat]} one symbol"] += len(read[beat]) == 1
                        if len(read[beat]) == 1:
                            symbols[beat][next(iter(read[beat]))] += 1
            print(
                f"  {name} (anchor {anchor}) | {unit}: {len(body)} words, written {found.total} ({found.total / len(body):.3f})"
            )
            for beat in two_beats.BEATS:
                kind = BEAT_NAMES[beat]
                print(
                    f"    {kind:6} beat: writes {counts[kind]}, of them one symbol {counts[kind + ' one symbol']}; "
                    f"{len(symbols[beat])} different symbols, {entropy(symbols[beat]):.2f} bits a word"
                )
            print(
                f"    written by both beats (which beat it was is not readable without the order): {counts['both beats']}"
            )
            top = symbols[two_beats.WINDOW].most_common(5)
            print(
                "    the commonest cuts of the window: "
                + ", ".join(f"{cut.prefix or '(bare)'}+{cut.at}@r{cut.ring} {count}" for cut, count in top)
            )


if __name__ == "__main__":
    main()
