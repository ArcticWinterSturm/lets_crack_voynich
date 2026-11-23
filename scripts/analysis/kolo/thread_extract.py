"""
The last layer read off the envelope under a thread, on words (RemoteFox 8 Nov 2026: "chceme najit vrchni level
algoritmu, to co se stane pred tim a ve chvili kdy pisar opisuje z kola neco"; "kdyz navrhnes algoritmus ze to nejak
otocis, nekam das nit, tak proste to samy musi platit i o radek niz; neni to cely algoritmus, je to posledni layer";
"proc tady urizne levou cast, proc tady pravou, proc tady jen jeden znak, nemusime odpovedet na vsechno, ale idealne
na co nejvic"). Grouping 12|34 (rings 1, 2 and dairal stand, rings 3, 4 and the centre turn by delta; delta = the
middle of a place of the row minus 308.55, the line of the start of the disc: -24.0 brings it onto 171 q4; the beak
named in the output is the v of ring 3, thread.beak, next to t q4 at -24.0). Box.wheel.thread, every variant of the canon, rings 1, 2,
3, 4, the centre and dairal; cuts in two variants, wlr (whole, left, right: Fable's prototype) and wlri (+ inner),
sign counted beside.

Per line  the solver: at every whole degree of delta the fewest positions of the thread that spell the line (the
          thread may stay across words), the turn(s) with the fewest; at the best turn every word with its pieces
          (ring, item, cut), the thread (row place and quarter in the drawn register) and what holds in every simplest
          solution (the split of the word, ring and cut of each piece, whether the word shares the thread with the one
          before) against what is free. One-thread words (every piece under one thread) exactly over delta.
Hypotheses (Fable, 8 Nov 2026; carried over unchanged, listed line by line where they hold and where not)
          H1  a turn per line or paragraph carried to the next line: does the next line reach its own best one-thread
              count at the turn of the line before; neighbouring lines with meeting best arcs against the lines in
              shuffled order (2000 shuffles, the same code).
          H2  one-thread words per line and page by delta; neighbouring pairs from one thread.
          H3  families qo- / ch- sh- / the rest: the most one-thread words over delta and at which turn.
          H4  at the paragraph's turn, where the piece from the disc of qo- words falls (the part after qokar's cut is
              a fact of the register in 12|34).
          H5  repeated and nearly repeated neighbours (one letter changed, added or dropped) share one thread more
              than other neighbours?
Why       for every word at its line's best turn the cut of every piece that is the same in every one-thread
          composition of the fewest pieces and of the fewest + 1; beside it the context (position in the word,
          length, ring, the row sign under the thread, the previous piece and word, line start, pins = a piece that
          stands on the wheel at one place only); counts and examples.
Column    f66r: the sign of the column at a line against the beak at the line's best turn and the row place of its
          first thread.
Plant     --text plant_paragraph | plant_line: the f66r layout (lines, paragraphs, word lengths) written by a known
          last layer: 12|34, a turn per paragraph (or per line), a random thread per word, the left part of the
          ring-1 item and the right part of the ring-3/4 item under it (the I290 shape), about 4 % slips (a piece
          from elsewhere, a piece dropped), no filler. On the first the turn of the paragraph, the cut rule and the
          carry-over to the next line must come out; on the second the carry-over must not.

Addendum (8 Nov 05:31, --task): one piece of an item at a thread (clean); i290 = the turn -30 of f66r line 5
carried unchanged to every line (positions, rank among 360 degrees, one-thread words; the lines where it is best word
by word); inner = where the thread falls inside an inner piece of a simplest solution (wlri; anywhere = a wildcard);
single = the one-letter pieces of the simplest solutions (glyph, ring, cut, place in the word; ring 2 = the sign the
thread points at; a-family cuts apart); plant_h1 = H1 twice on a plant (--text plant_two: two positions a word), by
one-thread words and by the solver's fewest positions; twodisc = 12|34 against two turning discs on one 2-degree
grid. The solver's rows are kept in --cache.

No verdict, no coverage threshold: a reading of the data.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/thread_extract.py --page f66r [--text manuscript|plant_paragraph|plant_line] [--variants wlr,wlri] > results/2026-11-08_thread_envelope/thread_extract_f66r_run.txt
"""

from __future__ import annotations

import random
import argparse
import collections

from box import sources
from box.sources import f66r
from box.sources import wheel as data
from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope

GROUPING = "12|34"
TWO_DISC_GROUPINGS = (GROUPING, *thread.TWO_TURN_GROUPINGS)
TURNS = tuple(float(d) for d in range(-180, 180))
SHUFFLES = 2000
SLIP = 0.04
SEED = 8_11_2026


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--page", default="f66r")
    p.add_argument("--text", choices=("manuscript", "plant_paragraph", "plant_line", "plant_two"), default="manuscript")
    p.add_argument("--task", choices=("report", "i290", "inner", "single", "plant_h1", "twodisc"), default="report")
    p.add_argument("--cache", default="results/2026-11-08_thread_envelope/solver", help="folder of the solver's rows per page, text and cuts")
    p.add_argument("--variants", default="wlr,wlri")
    p.add_argument("--lines", default="", help="the demo lines (1-based, comma separated): what holds in every simplest solution")
    p.add_argument("--paragraph", type=int, default=0, help="the demo lines are the lines of this paragraph (1-based)")
    return p.parse_args()


class Line:
    def __init__(self, number: int, locus: str, paragraph: int, written: list[str], variants: list[tuple]) -> None:
        self.number, self.locus, self.paragraph, self.written, self.variants = number, locus, paragraph, written, variants


def manuscript_lines(page: str) -> tuple[list[Line], str]:
    if page == "f66r":
        raw = f66r.lines("paper")
        his = sources.page("f66r")[0]
    else:
        his = sources.page(page)[0]
        raw = his.lines()
    by_locus = {line[0].locus: k for k, par in enumerate(his.paragraphs) for line in par if line}
    out, para = [], 0
    for k, line in enumerate(raw):
        para = by_locus.get(line[0].locus, para)
        out.append(Line(k + 1, line[0].locus, para, [w.written for w in line], [envelope.decompose(w).variants for w in line]))
    return out, raw[0][0].source.name


def plant_lines(layout: list[Line], per: str, rng: random.Random) -> tuple[list[Line], dict]:
    """The layout written by the I290 shape at a turn per paragraph or per line (module docstring, Plant)."""
    truth: dict = {"per": per, "turns": {}}
    out = []
    turn = None
    for line in layout:
        key = line.paragraph if per == "paragraph" else line.number
        if key not in truth["turns"]:
            truth["turns"][key] = float(rng.randrange(-180, 180))
        turn = truth["turns"][key]
        written = [plant_word(rng, turn, len("".join(variants[0].letters))) for variants in line.variants]
        out.append(Line(line.number, line.locus, line.paragraph, written, [envelope.decompose_spellings((w,)) for w in written]))
    return out, truth


def cuts_between_signs(item: data.GlyphItem) -> list[int]:
    return [g for g in range(1, len(item.glyphs)) if not (item.glyphs[g].text == "h" and item.glyphs[g - 1].text in ("c", "s"))]


def plant_word(rng: random.Random, turn: float, length: int) -> str:
    """One word: a random thread, left of the ring-1 item + right of the ring-3/4 item under it, length nearest the
    manuscript word's; with probability SLIP one piece is replaced by a piece of another item or dropped."""
    best = None
    for _ in range(40):
        theta = rng.uniform(0, 360)
        point = thread.arc(theta, theta + 1e-6)
        outer = [(i, g) for i in thread.glyph_items(1) for g in cuts_between_signs(i) if thread.meet(thread.arc(i.glyphs[g - 1].start, i.glyphs[g].end), point)]
        inner = [(i, g) for r in (3, 4) for i in thread.glyph_items(r) for g in cuts_between_signs(i) if thread.meet(thread.arc(i.glyphs[g - 1].start + turn, i.glyphs[g].end + turn), point)]
        if not outer or not inner:
            continue
        (top, b), (bottom, a) = rng.choice(outer), rng.choice(inner)
        left, right = "".join(g.text for g in top.glyphs[:b]), "".join(g.text for g in bottom.glyphs[a:])
        if "@" in left + right:
            continue
        if best is None or abs(len(left + right) - length) < abs(len(best[0] + best[1]) - length):
            best = (left, right)
    left, right = best
    if rng.random() < SLIP:
        other = rng.choice([i for r in (1, 3, 4) for i in thread.glyph_items(r) if "@" not in i.text])
        if rng.random() < 0.5:
            right = "" if rng.random() < 0.5 else other.text[-len(right):]
        else:
            left = other.text[: len(left)]
    return (left + right) or right or left


def one_thread_sets(line: Line, cuts: frozenset[str], cache: dict) -> list:
    out = []
    for written, variants in zip(line.written, line.variants):
        key = (written, cuts)
        if key not in cache:
            comps = [c for v in variants for c in thread.compositions(v, thread.ALL_CUTS, groupings=(GROUPING,))]
            pairs = thread.disc_pairs(comps, cuts)
            cache[key] = (comps, pairs, thread.turn_arcs(pairs))
        out.append(cache[key])
    return out


def best_arcs(profile: list[tuple[float, float, int]]) -> tuple[int, list[tuple[float, float]]]:
    top = max(count for _, _, count in profile)
    return top, [(lo, hi) for lo, hi, count in profile if count == top]


def count_at(profile, delta: float) -> int:
    delta = thread.signed(delta)
    delta = -180.0 if delta == 180.0 else delta
    for lo, hi, count in profile:
        if lo - 1e-9 <= delta < hi:
            return count
    return profile[-1][2]


def arcs_text(arcs: list[tuple[float, float]], most: int = 6) -> str:
    shown = [f"{lo:+.1f}..{hi:+.1f} ({thread.beak((lo + hi) / 2)})" for lo, hi in arcs[:most]]
    return ", ".join(shown) + (f" and {len(arcs) - most} more" if len(arcs) > most else "")


def solve(line: Line, cuts: frozenset[str]) -> tuple[list[tuple[float, int, int]], float]:
    """(delta, positions, skipped) at every whole degree; the best delta (fewest positions, then the middle of the
    longest run of best degrees)."""
    rows = []
    for delta in TURNS:
        walk = readers.line_walk(line.variants, GROUPING, (delta,), cuts)
        rows.append((delta, walk.positions, len(walk.skipped)))
    least = min((skipped, positions) for _, positions, skipped in rows)
    best = [delta for delta, positions, skipped in rows if (skipped, positions) == least]
    return rows, best


def runs_of(degrees: list[float]) -> list[tuple[float, float]]:
    out: list[list[float]] = []
    for d in degrees:
        if out and abs(d - out[-1][1] - 1) < 1e-9:
            out[-1][1] = d
        else:
            out.append([d, d])
    if len(out) > 1 and out[0][0] == -180.0 and out[-1][1] == 179.0:
        out[0][0] = out[-1][0] - 360
        out.pop()
    return [(a, b) for a, b in out]


def holds_everywhere(line: Line, delta: float, cuts: frozenset[str]) -> list[dict]:
    """For every word, at delta: the splits, the (ring, cut) of each piece and the sharing with the word before that
    occur in some simplest solution of the line (readers.optimum_with)."""
    turns = (delta,)
    states = readers.forward(line.variants, GROUPING, turns, cuts)
    best = states[-1].count
    out = []
    for at, variants in enumerate(line.variants):
        if not advance_ok(states[at], variants, turns, cuts, at):
            out.append({"skipped": True})
            continue
        splits = {}
        alone = {}
        for variant in variants:
            for bounds in variant.walk(0, (0,)):
                spans = frozenset(zip(bounds, bounds[1:]))
                got = readers.advance(readers.start_states(), (variant,), GROUPING, turns, cuts, only=lambda v, s, e, spot, spans=spans: (s, e) in spans)
                if got.states:
                    alone[(variant.number, bounds)] = (variant, got.count)
        least = min(count for _, count in alone.values()) if alone else 0
        for (number, bounds), (variant, count) in alone.items():
            if count <= least + 2:
                spans = set(zip(bounds, bounds[1:]))
                got = readers.optimum_with(line.variants, states, at, GROUPING, turns, cuts, only=lambda v, s, e, spot, n=variant.number, spans=spans: v.number == n and (s, e) in spans)
                if got == best:
                    splits[(variant.number, bounds)] = variant
        pieces = collections.defaultdict(set)
        for (number, bounds), variant in splits.items():
            for k, (s, e) in enumerate(zip(bounds, bounds[1:])):
                for ring, cut in {(spot.ring, spot.cut) for spot in thread.spots(variant.letters[s:e], cuts)}:
                    got = readers.optimum_with(line.variants, states, at, GROUPING, turns, cuts, only=lambda v, s2, e2, sp, n=number, sb=(s, e), keep=(ring, cut), spans=set(zip(bounds, bounds[1:])): v.number == n and (s2, e2) in spans and ((s2, e2) != sb or (sp.ring, sp.cut) == keep))
                    if got == best:
                        pieces[(number, bounds, k)].add((ring, cut))
        share = {}
        if at > 0:
            for stay in (True, False):
                share[stay] = readers.optimum_with(line.variants, states, at, GROUPING, turns, cuts, stay=stay) == best
        out.append({"splits": splits, "pieces": pieces, "share": share})
    return out


def advance_ok(state, variants, turns, cuts, at) -> bool:
    return bool(readers.advance(state, variants, GROUPING, turns, cuts, at).states)


def ring_name(ring: int) -> str:
    return {data.CENTRE_RING: "c", data.OUTSIDE_RING: "o"}.get(ring, str(ring))


def show_line(line: Line, cuts: frozenset[str], name: str, rows, best: list[float], sets, detailed: bool, at: float | None = None) -> None:
    runs = runs_of(best)
    longest = max(runs, key=lambda r: r[1] - r[0])
    delta = float((round((longest[0] + longest[1]) / 2) + 180) % 360 - 180) if at is None else at
    positions = next(p for d, p, _ in rows if d == delta)
    skipped = next(s for d, _, s in rows if d == delta)
    walk = readers.line_walk(line.variants, GROUPING, (delta,), cuts, keep_path=True)
    print(f"\n== line {line.number} ({line.locus}, paragraph {line.paragraph + 1}), {name}: {' '.join(line.written)}")
    print(f"   fewest positions {positions} for {len(line.written) - skipped} words ({positions / max(1, len(line.written) - skipped):.2f} a word) at delta {', '.join(f'{a:+.0f}..{b:+.0f}' for a, b in runs[:8])}{' ...' if len(runs) > 8 else ''}; shown at {delta:+.0f} (beak on {thread.beak(delta)})")
    one = [w for w, (_, _, arcs) in zip(line.written, sets) if thread.holds_at(arcs, delta)]
    print(f"   from one thread at {delta:+.0f}: {len(one)} ({' '.join(one) or '-'})")
    found = readers.positions(walk.path, GROUPING, (delta,))
    by_word = collections.defaultdict(list)
    for k, position in enumerate(found):
        for word, variant, start, end, spot in position["pieces"]:
            by_word[word].append((k, envelope.render(spot.letters), spot, position))
    held = holds_everywhere(line, delta, cuts) if detailed else [{"skipped": None}] * len(line.written)
    for w, written in enumerate(line.written):
        if not by_word[w]:
            print(f"   {written:>12} = (no decomposition)")
            continue
        parts = " + ".join(f"{letters}(r{ring_name(spot.ring)} {spot.item} {spot.cut})" for _, letters, spot, _ in by_word[w])
        threads = []
        for k, _, _, position in by_word[w]:
            if not threads or threads[-1][0] != k:
                threads.append((k, "/".join(position["row"])))
        thread_text = " -> ".join(f"#{k + 1} {row}" for k, row in threads)
        info = held[w]
        if info.get("skipped") is None and "splits" not in info:
            free = "not analysed (not a demo line)"
        elif info.get("skipped"):
            free = "skipped"
        else:
            splits = {"+".join(envelope.render(v.letters[a:b]) for a, b in zip(bounds, bounds[1:])) for (_, bounds), v in info["splits"].items()}
            fixed = []
            for (number, bounds, k), options in sorted(info["pieces"].items(), key=lambda kv: (kv[0][1], kv[0][2])):
                if len(info["splits"]) == 1:
                    rings = {r for r, _ in options}
                    kinds = {c for _, c in options}
                    fixed.append(f"{'/'.join('r' + ring_name(r) for r in sorted(rings))} {'/'.join(sorted(kinds))}")
            share = info["share"]
            if share:
                share_text = "always shares the thread with the word before" if share[True] and not share[False] else "never shares" if share[False] and not share[True] else "sharing free"
            else:
                share_text = "line start"
            free = f"splits in every simplest solution: {' | '.join(sorted(splits))}" + (f"; pieces {' ; '.join(fixed)}" if fixed else "") + f"; {share_text}"
        print(f"   {written:>12} = {parts}   thread {thread_text}")
        print(f"   {'':>12}   [{free}]")


def page_report(lines: list[Line], name: str, cuts: frozenset[str], cache: dict, detail: set[int], truth: dict | None) -> dict:
    print(f"\n######## cuts {name} ({', '.join(sorted(cuts))})")
    sets_by_line = [one_thread_sets(line, cuts, cache) for line in lines]
    profiles = [thread.count_profile([arcs for _, _, arcs in sets]) for sets in sets_by_line]
    page_profile = thread.count_profile([arcs for sets in sets_by_line for _, _, arcs in sets])
    words = sum(len(line.written) for line in lines)
    top, arcs = best_arcs(page_profile)
    low = min(count for _, _, count in page_profile)
    print(f"\n## H2: words from one thread on the page: {low} to {top} of {words} over delta; most at {arcs_text(arcs)}; at -24: {count_at(page_profile, -24.0)}, at -30: {count_at(page_profile, -30.0)}")
    solved = {}
    print("\n## per line: one-thread words (most, at which delta), fewest thread positions (solver, at which delta)")
    for line, profile in zip(lines, profiles):
        rows, best = solve(line, cuts)
        solved[line.number] = (rows, best)
        most, where = best_arcs(profile)
        positions = min(p for _, p, s in rows if s == min(s2 for _, _, s2 in rows))
        print(f"   line {line.number:2d} ({line.locus}, par {line.paragraph + 1}) {len(line.written):2d} words: one thread up to {most} at {arcs_text(where, 3)}; fewest positions {positions} ({positions / len(line.written):.2f} a word) at {', '.join(f'{a:+.0f}..{b:+.0f}' for a, b in runs_of(best)[:4])}")
    print("\n## the solver line by line at its best turn: word = pieces (ring, item, cut), thread = position number and the row place under it (drawn register); [what holds in every simplest solution]")
    for line, sets in zip(lines, sets_by_line):
        rows, best = solved[line.number]
        show_line(line, cuts, name, rows, best, sets, line.number in detail)
    hypotheses(lines, profiles, sets_by_line, solved, cuts)
    why(lines, sets_by_line, profiles, cuts)
    if truth is not None:
        plant_check(lines, profiles, truth, cuts)
    return {"profiles": profiles, "solved": solved}


def hypotheses(lines: list[Line], profiles, sets_by_line, solved, cuts) -> None:
    best = [best_arcs(p) for p in profiles]
    print("\n## H1: the turn of a line carried unchanged to the next line (one-thread words); and the paragraph's turn")
    held = 0
    for k in range(1, len(lines)):
        top_prev, arcs_prev = best[k - 1]
        own, _ = best[k]
        carried = max(count_at(profiles[k], (lo + hi) / 2) for lo, hi in arcs_prev)
        counts = sorted((count_at(profiles[k], d) for d in TURNS), reverse=True)
        rank = 1 + sum(c > carried for c in counts)
        holds = carried == own
        held += holds
        print(f"   line {lines[k - 1].number:2d} -> {lines[k].number:2d}: carried {carried} of own best {own} ({'holds' if holds else 'not'}), rank of the carried turn {rank} of 360 degrees")
    observed = meeting_neighbours(best, list(range(len(lines))))
    rng = random.Random(SEED)
    shuffled = []
    for _ in range(SHUFFLES):
        order = list(range(len(lines)))
        rng.shuffle(order)
        shuffled.append(meeting_neighbours(best, order))
    mean = sum(shuffled) / len(shuffled)
    p = sum(s >= observed for s in shuffled) / len(shuffled)
    print(f"   neighbouring lines whose best arcs meet: {observed} of {len(lines) - 1}; lines in shuffled order {mean:.2f} (share of shuffles >= observed {p:.3f}); the next line at its own best under the carried turn: {held} of {len(lines) - 1}")
    paragraphs = sorted({line.paragraph for line in lines})
    for para in paragraphs:
        members = [k for k, line in enumerate(lines) if line.paragraph == para]
        profile = thread.count_profile([arcs for k in members for _, _, arcs in sets_by_line[k]])
        top, arcs = best_arcs(profile)
        delta = (arcs[0][0] + arcs[0][1]) / 2
        at_own = [lines[k].number for k in members if count_at(profiles[k], delta) == best[k][0]]
        print(f"   paragraph {para + 1}: held turn {arcs_text(arcs, 3)} gives {top} one-thread words; lines at their own best there: {at_own or '-'} of {[lines[k].number for k in members]}")

    print("\n## H2: neighbouring pairs from one thread at the line's best one-thread turn")
    for k, line in enumerate(lines):
        _, arcs = best[k]
        delta = (arcs[0][0] + arcs[0][1]) / 2
        theta = [thread.thread_arcs(pairs, delta) for _, pairs, _ in sets_by_line[k]]
        pairs = [f"{line.written[p]} {line.written[p + 1]}" for p in range(len(theta) - 1) if theta[p] and theta[p + 1] and thread.arcs_meet(theta[p], theta[p + 1])]
        run, first = thread.longest_run(theta)
        print(f"   line {line.number:2d} at {delta:+.1f}: pairs {len(pairs)} ({'; '.join(pairs) or '-'}), longest run {run}" + (f" from {line.written[first]}" if run > 1 else ""))

    print("\n## H3: families and the most one-thread words over delta")
    families = {"qo-": lambda w: w.startswith("qo"), "ch-/sh-": lambda w: w.startswith(("ch", "sh")), "rest": lambda w: not w.startswith(("qo", "ch", "sh"))}
    for family, member in families.items():
        sets = [arcs for line, s in zip(lines, sets_by_line) for w, (_, _, arcs) in zip(line.written, s) if member(w)]
        names = [w for line in lines for w in line.written if member(w)]
        if not sets:
            continue
        profile = thread.count_profile(sets)
        top, arcs = best_arcs(profile)
        delta = (arcs[0][0] + arcs[0][1]) / 2
        at = sorted({w for line, s in zip(lines, sets_by_line) for w, (_, _, a) in zip(line.written, s) if member(w) and thread.holds_at(a, delta)})
        never = sorted({w for line, s in zip(lines, sets_by_line) for w, (_, _, a) in zip(line.written, s) if member(w) and a == ()})
        print(f"   {family}: at most {top} of {len(names)} at {arcs_text(arcs, 3)}: {' '.join(at)}; never from one thread: {len(never)} types ({' '.join(never[:20])}{' ...' if len(never) > 20 else ''})")

    print("\n## H4: qo- words at the paragraph's turn: the piece from the disc and the row place of the thread")
    for para in sorted({line.paragraph for line in lines}):
        members = [k for k, line in enumerate(lines) if line.paragraph == para]
        profile = thread.count_profile([arcs for k in members for _, _, arcs in sets_by_line[k]])
        _, arcs = best_arcs(profile)
        delta = (arcs[0][0] + arcs[0][1]) / 2
        seen = collections.Counter()
        for k in members:
            for w, (comps, _, _) in zip(lines[k].written, sets_by_line[k]):
                if not w.startswith("qo"):
                    continue
                for c in comps:
                    if not c.cuts <= cuts or c.discs(GROUPING) is None or not c.spots or c.spots[0].item != "qokar":
                        continue
                    a, b = c.discs(GROUPING)
                    if a is None or b is None:
                        continue
                    common = thread.meet(a, thread.shifted(b, delta))
                    if common is None:
                        continue
                    disc = [s for s in c.spots if thread.ring_disc(GROUPING)[s.ring] == 1]
                    seen[(w, c.spots[0].glyph_end, " + ".join(f"{envelope.render(s.letters)} r{ring_name(s.ring)} {s.item} {s.cut}" for s in disc), "/".join(thread.row_names(common)))] += 1
        print(f"   paragraph {para + 1} at {delta:+.1f} ({thread.beak(delta)}): " + ("; ".join(f"{w} = qokar[:{g}] + {disc} @ {row}" for (w, g, disc, row) in sorted(seen)) or "no qo- word from one thread with qokar"))

    print("\n## H5: repeated and nearly repeated neighbours against other neighbours: from one thread at a common angle at the line's best turn")
    near = collections.Counter()
    examples = collections.defaultdict(list)
    for k, line in enumerate(lines):
        _, arcs = best[k]
        delta = (arcs[0][0] + arcs[0][1]) / 2
        theta = [thread.thread_arcs(pairs, delta) for _, pairs, _ in sets_by_line[k]]
        for p in range(len(line.written) - 1):
            kind = "near" if close(line.written[p], line.written[p + 1]) else "other"
            shared = bool(theta[p] and theta[p + 1] and thread.arcs_meet(theta[p], theta[p + 1]))
            near[(kind, shared)] += 1
            if kind == "near":
                examples[shared].append(f"{line.written[p]} {line.written[p + 1]} (line {line.number})")
    for kind in ("near", "other"):
        total = near[(kind, True)] + near[(kind, False)]
        print(f"   {kind}: {near[(kind, True)]} of {total} share a thread")
    print(f"   near and shared: {'; '.join(examples[True]) or '-'}")
    print(f"   near, not shared: {'; '.join(examples[False]) or '-'}")


def close(a: str, b: str) -> bool:
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    short, long = sorted((a, b), key=len)
    return any(long[:k] + long[k + 1 :] == short for k in range(len(long)))


def meeting_neighbours(best, order: list[int]) -> int:
    n = 0
    for a, b in zip(order, order[1:]):
        if any(thread.meet(thread.arc(x0, x1), thread.arc(y0, y1)) is not None for x0, x1 in best[a][1] for y0, y1 in best[b][1]):
            n += 1
    return n


def pins() -> set[tuple[str, ...]]:
    return {letters for letters, found in thread.spot_index().items() if len({(s.ring, s.place) for s in found}) == 1}


def why(lines: list[Line], sets_by_line, profiles, cuts) -> None:
    """The cut of every piece the same in every one-thread composition at the line's best turn (fewest pieces and
    fewest + 1), with its context."""
    print("\n## why left, why right, why one sign: the cut fixed in every one-thread composition of the word at its line's best turn")
    pinned = pins()
    table = collections.defaultdict(collections.Counter)
    shown = collections.defaultdict(list)
    for k, line in enumerate(lines):
        _, arcs = best_arcs(profiles[k])
        delta = (arcs[0][0] + arcs[0][1]) / 2
        for w, (written, (comps, _, _)) in enumerate(zip(line.written, sets_by_line[k])):
            at = [c for c in comps if c.cuts <= cuts and (t := c.turns(GROUPING)) is not False and (t is True or thread.holds_at((t,), delta))]
            if not at:
                continue
            least = min(c.size for c in at)
            for slack in (0, 1):
                chosen = [c for c in at if c.size <= least + slack]
                by_split = collections.defaultdict(set)
                for c in chosen:
                    for p, spot in enumerate(c.spots):
                        by_split[(c.size, p, c.bounds[p], c.bounds[p + 1])].add(spot.cut)
                fixed = {key: cuts_ for key, cuts_ in by_split.items() if len(cuts_) == 1}
                if slack == 0:
                    sample = chosen[0]
                for (size, p, a, b), cut_set in fixed.items():
                    cut = next(iter(cut_set))
                    variant_letters = next(v.letters for v in line.variants[w] if v.number == sample.variant) if slack == 0 else None
                    context = {
                        "position": "first" if p == 0 else "last" if p == size - 1 else "middle",
                        "pieces": str(size),
                        "word length": str(min(len(written), 9)),
                        "line start": "first word" if w == 0 else "later",
                    }
                    for name, value in context.items():
                        table[(slack, name, value)][cut] += 1
                    if slack == 0 and variant_letters is not None:
                        piece = variant_letters[a:b]
                        table[(0, "pin", "pin" if piece in pinned else "not a pin")][cut] += 1
                        rings = {s.ring for c in chosen if c.size == size and c.bounds[p : p + 2] == (a, b) for s in c.spots[p : p + 1]}
                        table[(0, "ring", "/".join("r" + ring_name(r) for r in sorted(rings)))][cut] += 1
                        previous = envelope.render(next(v.letters for v in line.variants[w - 1])[-1:]) if w > 0 and line.variants[w - 1] else "-"
                        table[(0, "previous word ends", previous)][cut] += 1
                        if len(shown[(cut, context["position"])]) < 6:
                            shown[(cut, context["position"])].append(f"{written}:{envelope.render(piece)}")
    for slack in (0, 1):
        print(f"   {'fewest pieces' if slack == 0 else 'fewest + 1'}:")
        names = sorted({name for s, name, _ in table if s == slack})
        for name in names:
            rows = [(value, counter) for (s, n, value), counter in sorted(table.items()) if s == slack and n == name]
            text = "; ".join(f"{value}: " + " ".join(f"{cut} {count}" for cut, count in counter.most_common()) for value, counter in rows[:14])
            print(f"     {name}: {text}")
    print("   examples (word:piece) by cut and position:")
    for (cut, position), found in sorted(shown.items()):
        print(f"     {cut:6s} {position:6s} {' '.join(found)}")


def plant_check(lines: list[Line], profiles, truth: dict, cuts) -> None:
    print(f"\n## plant check (turn per {truth['per']}): the true turn against the best one-thread arcs")
    for line, profile in zip(lines, profiles):
        key = line.paragraph if truth["per"] == "paragraph" else line.number
        delta = truth["turns"][key]
        top, arcs = best_arcs(profile)
        print(f"   line {line.number:2d}: true {delta:+.0f} gives {count_at(profile, delta)} of {len(line.written)}; best {top} at {arcs_text(arcs, 3)}; {'found' if any(lo <= delta <= hi for lo, hi in arcs) else 'not found'}")


def column_check(lines: list[Line], result: dict) -> None:
    print("\n## f66r column: the sign of the column at a line against the beak at its best turn and its first thread")
    signs = {sign.line: sign.word.written for sign in f66r.column() if sign.kind == "sign"}
    for line in lines:
        if line.number not in signs:
            continue
        rows, best = result["solved"][line.number]
        runs = runs_of(best)
        longest = max(runs, key=lambda r: r[1] - r[0])
        delta = float((round((longest[0] + longest[1]) / 2) + 180) % 360 - 180)
        walk = readers.line_walk(line.variants, GROUPING, (delta,), thread.PROTOTYPE_CUTS, keep_path=True)
        first = readers.positions(walk.path, GROUPING, (delta,))
        print(f"   line {line.number:2d}: column {signs[line.number]!r}; beak at {delta:+.0f} on {thread.beak(delta)}; first thread on {'/'.join(first[0]['row']) if first else '-'}")


def main() -> None:
    args = parse_args()
    lines, source = manuscript_lines(args.page)
    truth = None
    if args.text == "plant_two":
        lines, truth = plant_two_lines(lines, random.Random(SEED))
        source = f"plant (two thread positions a word, a turn per paragraph) in the layout of {args.page}, seed {SEED}"
        print(f"# plant truth: turn per {truth['per']}: " + ", ".join(f"{k}: {v:+.0f}" for k, v in truth["turns"].items()))
    elif args.text != "manuscript":
        lines, truth = plant_lines(lines, args.text.removeprefix("plant_"), random.Random(SEED))
        source = f"plant ({args.text}) in the layout of {args.page}, seed {SEED}"
        print(f"# plant truth: turn per {truth['per']}: " + ", ".join(f"{k}: {v:+.0f}" for k, v in truth["turns"].items()))
    print(f"# {args.page}, {len(lines)} lines, {sum(len(l.written) for l in lines)} words; text {source}; {sources.banner(sources.page('f58r')).split('|')[1].strip()}; grouping {GROUPING}, delta = middle of a row place - {thread.ROW_ZERO:.2f}")
    detail = {int(x) for x in args.lines.split(",") if x} | {line.number for line in lines if line.paragraph + 1 == args.paragraph}
    if args.task != "report":
        run_task(args, lines, truth)
        return
    cache: dict = {}
    result = None
    for name in args.variants.split(","):
        got = page_report(lines, name, thread.VARIANTS[name], cache, detail, truth)
        result = result or got
    if args.page == "f66r" and args.text == "manuscript":
        column_check(lines, result)


def run_task(args, lines: list[Line], truth: dict | None) -> None:
    """The tasks of the addendum of 8 Nov 05:31 (module docstring, Addendum)."""
    cuts = thread.VARIANTS["wlri" if args.task == "inner" else "wlr"]
    name = "wlri" if args.task == "inner" else "wlr"
    rows = solver_cache(args, lines, name, cuts)
    if args.task == "i290":
        i290_carried(lines, rows, cuts)
    elif args.task == "inner":
        inner_wildcard(lines, rows, cuts)
    elif args.task == "single":
        single_pieces(lines, rows, cuts)
    elif args.task == "plant_h1":
        plant_h1(lines, rows, cuts, truth)
    elif args.task == "twodisc":
        two_discs(lines)


def solver_cache(args, lines: list[Line], name: str, cuts: frozenset[str]) -> dict[int, list]:
    """The solver's rows (delta, positions, skipped) at every whole degree per line, kept in a json file."""
    import json
    from pathlib import Path

    path = Path(args.cache) / f"{args.page}_{args.text}_{name}.json"
    rows = {int(k): v for k, v in json.loads(path.read_text()).items()} if path.exists() else {}
    changed = False
    for line in lines:
        if line.number not in rows:
            rows[line.number] = [list(row) for row in solve(line, cuts)[0]]
            changed = True
    if changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({str(k): v for k, v in rows.items()}))
    return rows


def best_of(rows: list) -> list[float]:
    least = min((skipped, positions) for _, positions, skipped in rows)
    return [delta for delta, positions, skipped in rows if (skipped, positions) == least]


def i290_carried(lines: list[Line], rows: dict, cuts: frozenset[str]) -> None:
    """The turn of I290 (-30, f66r line 5) carried unchanged to every line: positions, rank, one-thread words."""
    delta = -30.0
    cache: dict = {}
    print(f"\n## I290 carried unchanged: the disc at {delta:+.0f} (beak on {thread.beak(delta)}) on every line; rank = 1 + degrees with fewer positions (fewer skipped first)")
    shown = []
    for line in lines:
        here = rows[line.number]
        at = next(r for r in here if r[0] == delta)
        rank = 1 + sum((s, p) < (at[2], at[1]) for _, p, s in here)
        ties = sum((s, p) == (at[2], at[1]) for _, p, s in here)
        sets = one_thread_sets(line, cuts, cache)
        one = [w for w, (_, _, arcs) in zip(line.written, sets) if thread.holds_at(arcs, delta)]
        best = min(p for _, p, s in here if s == min(s2 for _, _, s2 in here))
        print(f"   line {line.number:2d} ({line.locus}): {at[1]} positions for {len(line.written) - at[2]} words at {delta:+.0f} (best {best}), rank {rank} of 360 ({ties} degrees tie), from one thread {len(one)}: {' '.join(one) or '-'}")
        if rank == 1:
            shown.append(line)
    for line in shown:
        show_line(line, cuts, "wlr", rows[line.number], best_of(rows[line.number]), one_thread_sets(line, cuts, cache), True, at=delta)


def best_delta(rows: list) -> float:
    runs = runs_of(best_of(rows))
    longest = max(runs, key=lambda r: r[1] - r[0])
    return float((round((longest[0] + longest[1]) / 2) + 180) % 360 - 180)


def walked(line: Line, rows: list, cuts: frozenset[str]):
    delta = best_delta(rows)
    walk = readers.line_walk(line.variants, GROUPING, (delta,), cuts, keep_path=True)
    return delta, readers.positions(walk.path, GROUPING, (delta,))


def inner_wildcard(lines: list[Line], rows: dict, cuts: frozenset[str]) -> None:
    """Where the thread falls inside an inner piece of a simplest solution: which glyphs of the piece the common arc
    of its position meets, how far from the edge, and whether the piece is alone at its position."""
    print("\n## inner pieces (wlri) in one simplest solution per line at the line's best turn: where the thread falls in the piece")
    where = collections.Counter()
    by_size = collections.defaultdict(collections.Counter)
    expected = collections.Counter()
    alone = 0
    total = 0
    examples = collections.defaultdict(list)
    for line in lines:
        delta, found = walked(line, rows[line.number], cuts)
        for position in found:
            for word, _, start, end, spot in position["pieces"]:
                if spot.cut != thread.INNER:
                    continue
                total += 1
                if len(position["pieces"]) == 1:
                    alone += 1
                turn = delta if thread.ring_disc(GROUPING)[spot.ring] == 1 else 0.0
                common = thread.shifted(position["theta"], -turn)
                item = thread.glyph_item(spot.ring, spot.place)
                hit = [g - spot.glyph_start for g in range(spot.glyph_start, spot.glyph_end) if thread.meet(common, thread.arc(item.glyphs[g].start, item.glyphs[g].end)) is not None]
                size = spot.glyph_end - spot.glyph_start
                if not hit:
                    kind = "between glyphs"
                elif len(hit) == size:
                    kind = "anywhere in the piece"
                elif min(hit) == 0 and max(hit) < size - 1:
                    kind = "at its first glyph"
                elif max(hit) == size - 1 and min(hit) > 0:
                    kind = "at its last glyph"
                else:
                    kind = "inside, off the edges"
                where[kind] += 1
                by_size[min(size, 5)][kind] += 1
                expected[min(size, 5)] += inside_chance(item, spot, common)
                if len(examples[kind]) < 8:
                    examples[kind].append(f"{line.written[word]}:{envelope.render(spot.letters)} (r{ring_name(spot.ring)} {spot.item}, glyphs {hit} of {size})")
    print(f"   {total} inner pieces; alone at their position (the thread anywhere in their span) {alone}")
    for kind, n in where.most_common():
        print(f"   {kind}: {n}; e.g. {'; '.join(examples[kind])}")
    print("   by glyphs in the piece (5 = 5 or more); 'inside' expected if the common arc of the position (its width w) fell anywhere it meets the piece: max(0, b[n-1] - b[1] - w) / (b[n] - b[0] + w) a piece, b the glyph boundaries of the piece")
    for size in sorted(by_size):
        found = by_size[size]
        print(f"     {size} glyphs: {sum(found.values())} pieces: " + ", ".join(f"{kind} {n}" for kind, n in found.most_common()) + f"; inside expected {expected[size]:.1f}")


def inside_chance(item, spot, common) -> float:
    """The chance that an arc of the common arc's width, laid anywhere it meets the piece, misses both edge glyphs."""
    g = item.glyphs[spot.glyph_start : spot.glyph_end]
    if len(g) < 3:
        return 0.0
    width = common[1] - common[0]
    span = (g[-1].end - g[0].start) % 360
    middle = (g[-1].start - g[0].end) % 360
    return max(0.0, middle - width) / (span + width)


def single_pieces(lines: list[Line], rows: dict, cuts: frozenset[str]) -> None:
    """One-letter pieces of one simplest solution per line at its best turn: glyph, ring, cut, place in the word; a
    piece of the row (ring 2) is the sign of the place the thread points at; a-family cuts apart."""
    print("\n## one-letter pieces (wlr) in one simplest solution per line at the line's best turn")
    table = collections.Counter()
    examples = collections.defaultdict(list)
    total = pieces = 0
    for line in lines:
        delta, found = walked(line, rows[line.number], cuts)
        for position in found:
            for word, variant, start, end, spot in position["pieces"]:
                pieces += 1
                if len(spot.letters) != 1:
                    continue
                total += 1
                size = len(next(v.letters for v in line.variants[word] if v.number == variant))
                place = "whole word" if size == 1 else "first" if start == 0 else "last" if end == size else "middle"
                ring = "r2 (the row: the sign the thread points at)" if spot.ring == 2 else f"r{ring_name(spot.ring)}"
                family = "a-family cut" if spot.a_cut else spot.cut
                key = (envelope.render(spot.letters), ring, family, place)
                table[key] += 1
                if len(examples[key]) < 4:
                    examples[key].append(f"{line.written[word]} (line {line.number})")
    print(f"   {total} one-letter pieces of {pieces} pieces")
    by_ring = collections.Counter()
    for (glyph, ring, family, place), n in table.items():
        by_ring[(ring, family)] += n
    for (ring, family), n in by_ring.most_common():
        print(f"   {ring:44s} {family:12s} {n}")
    print("   by glyph, ring, cut and place in the word (most common):")
    for key, n in table.most_common(30):
        glyph, ring, family, place = key
        print(f"     {glyph:3s} {ring[:2]:3s} {family:12s} {place:10s} {n:3d}  e.g. {', '.join(examples[key])}")


def plant_h1(lines: list[Line], rows: dict, cuts: frozenset[str], truth: dict | None) -> None:
    """H1 on a plant twice: the best arcs of one-thread words and the turns where the solver needs fewest positions."""
    rng = random.Random(SEED)
    cache: dict = {}
    sets_by_line = [one_thread_sets(line, cuts, cache) for line in lines]
    profiles = [thread.count_profile([arcs for _, _, arcs in sets]) for sets in sets_by_line]
    one = [best_arcs(p)[1] for p in profiles]
    solver = [[(d - 0.5, d + 0.5) for d in best_of(rows[line.number])] for line in lines]
    for title, best in (("one-thread words", one), ("fewest positions", solver)):
        observed = meeting(best, list(range(len(lines))))
        null = []
        for _ in range(SHUFFLES // 4):
            order = list(range(len(lines)))
            rng.shuffle(order)
            null.append(meeting(best, order))
        found = 0
        if truth is not None:
            for line, arcs in zip(lines, best):
                key = line.paragraph if truth["per"] == "paragraph" else line.number
                delta = truth["turns"][key]
                found += any(lo - 0.5 <= delta <= hi + 0.5 for lo, hi in arcs)
        print(f"   H1 by {title}: neighbouring lines whose best turns meet {observed} of {len(lines) - 1}, lines in shuffled order {sum(null) / len(null):.2f} (share >= observed {sum(n >= observed for n in null) / len(null):.3f}); the true turn among a line's best: {found} of {len(lines)}")


def meeting(best: list, order: list[int]) -> int:
    return sum(any(thread.meet(thread.arc(a0, a1), thread.arc(b0, b1)) is not None for a0, a1 in best[a] for b0, b1 in best[b]) for a, b in zip(order, order[1:]))


def plant_two_lines(layout: list[Line], rng: random.Random) -> tuple[list[Line], dict]:
    """The H3 shape: a turn per paragraph, a word from two positions of the thread: the left part of a ring-1 item at
    one thread, then the I290 shape (left of ring 1 + right of ring 3/4) at another; about 4 % slips; lengths as the
    manuscript's."""
    truth: dict = {"per": "paragraph", "turns": {}}
    out = []
    for line in layout:
        turn = truth["turns"].setdefault(line.paragraph, float(rng.randrange(-180, 180)))
        written = []
        for variants in line.variants:
            target = len("".join(variants[0].letters))
            best = None
            for _ in range(20):
                head = left_piece(rng)
                rest = plant_word(rng, turn, max(2, target - len(head)))
                word = head + rest
                if best is None or abs(len(word) - target) < abs(len(best) - target):
                    best = word
            written.append(best)
        out.append(Line(line.number, line.locus, line.paragraph, written, [envelope.decompose_spellings((w,)) for w in written]))
    return out, truth


def left_piece(rng: random.Random) -> str:
    item = rng.choice([i for i in thread.glyph_items(1) if cuts_between_signs(i) and "@" not in i.text])
    cut = rng.choice(cuts_between_signs(item))
    return "".join(g.text for g in item.glyphs[:cut])


def two_discs(lines: list[Line]) -> None:
    """One-thread words per line, the most over a 2-degree grid: 12|34 against the groupings with two turning discs,
    both on the same grid (clean wlr)."""
    import numpy as np

    count = 180
    totals = collections.Counter()
    for line in lines:
        grids = {g: [] for g in TWO_DISC_GROUPINGS}
        for variants in line.variants:
            comps = [c for v in variants for c in thread.compositions(v, thread.PROTOTYPE_CUTS, groupings=TWO_DISC_GROUPINGS)]
            arcs = thread.turn_arcs(thread.disc_pairs(comps, thread.PROTOTYPE_CUTS))
            grids["12|34"].append(np.array([thread.holds_at(arcs, -180 + 2 * k) for k in range(count)]))
            for g in thread.TWO_TURN_GROUPINGS:
                regions = {d for c in comps if (d := c.discs(g)) is not None}
                grids[g].append(thread.two_turn_raster(sorted(regions, key=repr)))
        totals["words"] += len(line.written)
        for g, found in grids.items():
            totals[g] += int(sum(x.astype(int) for x in found).max()) if found else 0
    print("\n## two turning discs against 12|34 on the same 2-degree grid: one-thread words, the most per line, summed")
    for g in TWO_DISC_GROUPINGS:
        print(f"   {g:7s} {totals[g]} of {totals['words']} ({totals[g] / totals['words']:.3f})" + ("" if g == "12|34" else f", +{totals[g] - totals['12|34']} against 12|34"))


if __name__ == "__main__":
    main()
