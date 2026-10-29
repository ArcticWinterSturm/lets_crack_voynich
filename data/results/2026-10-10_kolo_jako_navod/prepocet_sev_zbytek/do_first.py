"""
Second count of the four claims the procedures lean on (report 'sev_zbytek').

(a) The seam table taken from the circular texts of the book (loci C and R without f57v, the text as written,
    free variants merged): how many groups of marks of rings 1, 3 and 4 fit it, how many words with o before
    a tall sign, how often qo stands on the wheel. Beside it the table of paragraphs (hands 1 to 3) in two
    forms: bucket (the table of FAKTA I90) and as written.
(b) What stands in rings 1 and 3 over every cut of the row.
(c) A word after a word (no mark between): how many fit, and how many when the words of each ring are dealt
    anew over its word places (marks stay where they are).
(d) Ring 4: neighbouring single signs as a seam of the text (last glyph -> first glyph), strong and against.

fits = the start of the word on the wheel is the commonest start of the text in the cell (last glyph of what
stands before, first glyph of the rest of the word); a cell with fewer than FLOOR pairs is not judged; a tie
is said.

Run from data/: PYTHONPATH=../scripts:<here> uv run --project .. --with quickjs --with cairosvg python <here>/do_first.py
"""

from __future__ import annotations

import lib
import random
import metrics
import word_parts
from collections import Counter

DEALS = 5000
STRONG, AGAINST, LEAST = 2.0, 0.5, 5
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")


def main() -> None:
    rings = lib.wheel()
    circle_lines = list(lib.locus_lines("CR", metrics.LAYERS["written"] + ("merged",)).values())
    tables = {
        "circles (written, merged)": lib.table(circle_lines),
        "paragraphs 123 bucket merged (I90)": lib.table(lib.paragraph_lines("bucket", "123")),
        "paragraphs 123 written merged": lib.table(lib.paragraph_lines("written", "123")),
    }
    for name, starts in tables.items():
        print(f"table {name}: {lib.pairs_in(starts)} pairs")

    print("\n===== (a) groups of marks: the last mark as the end, the word after it")
    found = groups(rings)
    for name, starts in tables.items():
        fits = ties = judged = 0
        print(f"\n  -- {name}")
        for group, word in found:
            last = lib.glyphs(group[-1].text)[-1]
            told = lib.judged(starts, last, lib.glyphs(word.text))
            start, first = lib.shape(lib.glyphs(word.text))
            marks = "".join(f"[{item.text}]" for item in group[-3:])
            where = f"{group[0].ring[-1]}. ring {group[0].start:5.1f}-{word.end:5.1f}"
            if told is None:
                cell = starts.get((last, first), Counter())
                print(f"     {where}  {marks:12} {word.text:10} after -{last:3} before {first:3} wheel {start:3} | not judged ({sum(cell.values())} pairs: {dict(cell)})")
                continue

            judged += 1
            fits += told[0]
            ties += told[0] and told[1]
            print(f"     {where}  {marks:12} {word.text:10} after -{last:3} before {first:3} wheel {start:3} | {'FITS' if told[0] else 'no  '}{' (tie)' if told[1] else ''} share {told[2]:.0%} of {told[4]}: {told[3]}")
        print(f"     fits {fits} of {judged} (of them ties {ties}); groups in all {len(found)}")

    print("\n===== (a) words with a tall sign right after the start (or after r, l): what stands before, what the tables say")
    tall = tall_words(rings)
    print("     by start: " + ", ".join(f"{start} {times}" for start, times in Counter(start for _, _, start, _ in tall).most_common()) + f"; in all {len(tall)}")
    literal = [item.text for name in TEXT_RINGS for item in rings[name] if not item.mark and any(g in lib.TALL for g in lib.glyphs(item.text, False)[:3])]
    print(f"     words with a tall sign among their first three glyphs, literally: {len(literal)}: {' '.join(literal)}")
    for name, starts in tables.items():
        fits = judged = 0
        notes = []
        for before, word, start, sign in tall:
            last = lib.glyphs(before.text)[-1]
            told = lib.judged(starts, last, lib.glyphs(word.text))
            if start != "o":
                continue
            if told is None:
                notes.append(f"{before.text}>{word.text} not judged")
                continue
            judged += 1
            fits += told[0]
            notes.append(f"{before.text}>{word.text} {'FITS' if told[0] else 'no'}{'(tie)' if told[1] else ''} {told[2]:.0%}/{told[4]}")
        print(f"  -- {name}: words with o before a tall sign: fits {fits} of {judged}\n       " + "; ".join(notes))
    print("\n     every tall word with the end before it:")
    for before, word, start, sign in tall:
        last = lib.glyphs(before.text, False)[-1]
        kind = "mark" if before.mark else "word"
        print(f"       {word.ring[-1]}. ring {word.start:5.1f}  {before.text:9} ({kind}, -{last}) > {word.text:9} start {start:3} tall {sign}")
    by_end = Counter((lib.glyphs(before.text, False)[-1], start) for before, word, start, sign in tall)
    print("     end -> start counts: " + ", ".join(f"-{last}>{start} {times}" for (last, start), times in sorted(by_end.items())))

    print("\n===== (a) qo on the wheel")
    words = [item for name in TEXT_RINGS for item in rings[name] if not item.mark]
    q_words = [item.text for item in words if "q" in item.text]
    print(f"     words on rings 1, 3, 4: {len(words)}; with q: {len(q_words)} ({' '.join(q_words)})")
    four = [(word.text, start) for _, word, start, _ in tall if start in ("nic", "o", "qo", "y")]
    print(f"     tall words with start nic, o, qo or y: {len(four)}; qo {sum(start == 'qo' for _, start in four)}")
    plain = [(word.text, start) for _, word, start, _ in tall if start in ("o", "qo")]
    print(f"     tall words with o or qo: {len(plain)}; qo {sum(start == 'qo' for _, start in plain)}")

    print("\n===== (b) the cuts of the row and what stands over them")
    row = rings["prstenec2"]
    for copy in range(4):
        last_sign, first_sign = row[(copy * 17 - 1) % 68], row[copy * 17]
        cut = (last_sign.end + ((first_sign.start - last_sign.end) % 360) / 2) % 360
        print(f"\n   copy {copy + 1}: 172 ends {last_sign.end:6.1f}, o starts {first_sign.start:6.1f} to {first_sign.end:6.1f}, cut (middle of the gap) {cut:6.1f}")
        for name in ("prstenec1", "prstenec3"):
            items = rings[name]
            over = [item for item in items if item.covers(cut)]
            after_cut = min((item for item in items if not item.mark), key=lambda item: (item.start - cut) % 360)
            after_172 = min((item for item in items if not item.mark), key=lambda item: (item.start - last_sign.end) % 360)
            first_any = min(items, key=lambda item: (item.start - cut) % 360)
            first_k = min((item for item in items if not item.mark and any(g in lib.TALL for g in lib.glyphs(item.text, False)) and ((item.end - cut) % 360) < 180), key=lambda item: (item.end - cut) % 360)
            print(f"     {name[-1]}. ring: over the cut {[f'{item.text} {item.start:.1f}-{item.end:.1f}' for item in over] or 'gap'}; first item starting after the cut {first_any.text} ({first_any.start:.1f}); first word starting after the cut {after_cut.text} ({after_cut.start:.1f}); first word starting after the end of 172 {after_172.text} ({after_172.start:.1f}); first word with a tall sign that ends after the cut {first_k.text} ({first_k.start:.1f}-{first_k.end:.1f})")
    print("\n   quarters by count of items (ring 1: 13 13 13 12): first item and first word of each")
    for name, sizes in (("prstenec1", (13, 13, 13, 12)), ("prstenec3", (8, 8, 8, 7)), ("prstenec4", (9, 9, 9, 8))):
        at, said = 0, []
        for size in sizes:
            part = rings[name][at : at + size]
            said.append(f"{part[0].text} / first word {next((item.text for item in part if not item.mark), '-')}")
            at += size
        print(f"     {name[-1]}. ring: " + "; ".join(said))

    print("\n===== (c) a word after a word, no mark between")
    rng = random.Random(20261011)
    for name, starts in tables.items():
        real = after_word(rings, starts)
        fits = sum(told[0] for _, _, told in real)
        print(f"\n  -- {name}: fits {fits} of {len(real)}")
        for ring in TEXT_RINGS:
            here = [(a, b, told) for a, b, told in real if a.ring == ring]
            print(f"       {ring[-1]}. ring {sum(t[0] for _, _, t in here)} of {len(here)}: " + "  ".join(f"{a.text}>{b.text} {'ANO' if told[0] else 'ne'}{'(tie)' if told[1] else ''}" for a, b, told in here))
        dealt_fits, dealt_judged, at_least = [], [], 0
        share_real = fits / len(real)
        for _ in range(DEALS):
            dealt = after_word(deal_words(rings, rng), starts)
            dealt_fits.append(sum(told[0] for _, _, told in dealt))
            dealt_judged.append(len(dealt))
            at_least += dealt_fits[-1] >= fits
        print(f"       words of each ring dealt anew over its word places, {DEALS} deals: fits on average {sum(dealt_fits) / DEALS:.2f} of {sum(dealt_judged) / DEALS:.2f} judged; at least {fits} fits in {at_least} deals ({at_least / DEALS:.1%}); share of fits real {share_real:.3f}, dealt {sum(dealt_fits) / sum(dealt_judged):.3f}")

    print("\n===== (a) groups: dealt anew")
    for name, starts in tables.items():
        real = [(lib.judged(starts, lib.glyphs(group[-1].text)[-1], lib.glyphs(word.text))) for group, word in found]
        real = [told for told in real if told is not None]
        fits, judged = sum(told[0] for told in real), len(real)
        counts = Counter()
        for _ in range(DEALS):
            dealt = [lib.judged(starts, lib.glyphs(group[-1].text)[-1], lib.glyphs(word.text)) for group, word in groups(deal_words(rings, rng))]
            dealt = [told for told in dealt if told is not None]
            counts[sum(told[0] for told in dealt), len(dealt)] += 1
        at_least = sum(times for (f, j), times in counts.items() if f >= fits)
        all_fit = sum(times for (f, j), times in counts.items() if f == j and j >= judged)
        as_good = sum(times for (f, j), times in counts.items() if j - f <= judged - fits and f >= fits)
        mean_f = sum(f * times for (f, j), times in counts.items()) / DEALS
        mean_j = sum(j * times for (f, j), times in counts.items()) / DEALS
        print(f"  -- {name}: real {fits} of {judged}; dealt (words of a ring over its word places): on average {mean_f:.2f} of {mean_j:.2f}; fits >= {fits} in {at_least} of {DEALS}; no more misfits and no fewer fits in {as_good}; all judged fit with at least {judged} judged in {all_fit}")
        only_groups = Counter()
        for _ in range(DEALS):
            words = [word for _, word in found]
            dealt_words = words[:]
            rng.shuffle(dealt_words)
            dealt = [lib.judged(starts, lib.glyphs(group[-1].text)[-1], lib.glyphs(word.text)) for (group, _), word in zip(found, dealt_words)]
            dealt = [told for told in dealt if told is not None]
            only_groups[sum(told[0] for told in dealt), len(dealt)] += 1
        at_least = sum(times for (f, j), times in only_groups.items() if f >= fits)
        as_good = sum(times for (f, j), times in only_groups.items() if j - f <= judged - fits and f >= fits)
        mean_f = sum(f * times for (f, j), times in only_groups.items()) / DEALS
        mean_j = sum(j * times for (f, j), times in only_groups.items()) / DEALS
        print(f"       the words after groups dealt anew among the groups only (the same {len(found)} words stay after marks): on average {mean_f:.2f} of {mean_j:.2f}; fits >= {fits} in {at_least} of {DEALS}; no more misfits and no fewer fits in {as_good}")

    print("\n===== (d) ring 4 as a chain of seams")
    ring4(rings, rng)


def groups(rings: dict[str, list[lib.Item]]) -> list[tuple[list[lib.Item], lib.Item]]:
    """
    Every run of marks of rings 1, 3 and 4 with the word that follows it, the ring taken as a circle.
    """
    out = []
    for name in TEXT_RINGS:
        items = rings[name]
        for place, item in enumerate(items):
            before = items[place - 1]
            if item.mark or not before.mark:
                continue

            run, at = [], place - 1
            while items[at % len(items)].mark and len(run) < len(items):
                run.insert(0, items[at % len(items)])
                at -= 1
            out.append((run, item))
    return out


def tall_words(rings: dict[str, list[lib.Item]]) -> list[tuple[lib.Item, lib.Item, str, str]]:
    """
    The words whose tall sign stands first, right after a start, or after r or l at the head of the word:
    the item before, the word, what stands before the tall sign, the tall sign.
    """
    out = []
    for name in TEXT_RINGS:
        items = rings[name]
        for place, item in enumerate(items):
            if item.mark:
                continue

            word = lib.glyphs(item.text, False)
            start, first = lib.shape(word)
            prefix, core, ending = word_parts.split(word)
            rest = core + ending
            if rest and rest[0] in lib.TALL:
                out.append((items[place - 1], item, start, rest[0]))
            elif start == "nic" and len(rest) > 1 and rest[0] in ("r", "l") and rest[1] in lib.TALL:
                out.append((items[place - 1], item, rest[0], rest[1]))
    return out


def after_word(rings: dict[str, list[lib.Item]], starts: dict) -> list[tuple[lib.Item, lib.Item, tuple]]:
    out = []
    for name in TEXT_RINGS:
        items = rings[name]
        for place, item in enumerate(items):
            before = items[place - 1]
            if item.mark or before.mark or (place == 0):
                continue

            told = lib.judged(starts, lib.glyphs(before.text)[-1], lib.glyphs(item.text))
            if told is not None:
                out.append((before, item, told))
    return out


def deal_words(rings: dict[str, list[lib.Item]], rng: random.Random) -> dict[str, list[lib.Item]]:
    """
    The words of every ring dealt anew over the word places of that ring; marks stay, angles stay with the place.
    """
    out = dict(rings)
    for name in TEXT_RINGS:
        items = rings[name]
        texts = [item.text for item in items if not item.mark]
        rng.shuffle(texts)
        dealt = iter(texts)
        out[name] = [item if item.mark else lib.Item(item.ring, item.place, next(dealt), False, item.start, item.end) for item in items]
    return out


def ring4(rings: dict[str, list[lib.Item]], rng: random.Random) -> None:
    items = rings["prstenec4"]
    for text_name, stack, hands in (("B as written (language B)", "written", None), ("hands 123 bucket merged", "bucket", "123"), ("hand 1 written", "written", "1"), ("hands 123 written", "written", "123"), ("circles written", None, None)):
        for merged in (False, True):
            if stack is None:
                lines = list(lib.locus_lines("CR", metrics.LAYERS["written"] + (("merged",) if merged else ())).values())
            elif hands is None:
                import corpus

                lines = [line for paragraph in corpus.paragraphs(metrics.LAYERS[stack] + (("merged",) if merged else ()), language="B") for line in paragraph]
            else:
                lines = lib.paragraph_lines(stack, hands, merged)
            pairs = Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]))
            total = sum(pairs.values())
            lasts, firsts = Counter(), Counter()
            for (last, first), times in pairs.items():
                lasts[last] += times
                firsts[first] += times

            def times_of(last: str, first: str) -> float | None:
                expected = lasts[last] * firsts[first] / total if total else 0
                return pairs[last, first] / expected if expected >= LEAST else None

            for step, said in ((1, "one by one"), (2, "every other"), (-1, "backwards"), (9, "nine places on")):
                for which in ("single signs only", "every item"):
                    rated, shown = [], []
                    for place, item in enumerate(items):
                        other = items[(place + step) % len(items)]
                        if which == "single signs only" and (not item.mark or not other.mark or len(lib.glyphs(item.text, merged)) > 1 or len(lib.glyphs(other.text, merged)) > 1):
                            continue

                        value = times_of(lib.glyphs(item.text, merged)[-1], lib.glyphs(other.text, merged)[0])
                        if value is not None:
                            rated.append(value)
                            if value >= STRONG or value <= AGAINST:
                                shown.append(f"{item.text}>{other.text} {value:.1f}")
                    strong, against = sum(v >= STRONG for v in rated), sum(v <= AGAINST for v in rated)
                    line = f"   {text_name:26} merged={merged!s:5} {said:14} {which:17}: {strong} strong, {against} against, of {len(rated)} rated"
                    if step == 1 and which == "single signs only":
                        line += "   " + " ".join(shown)
                    print(line)


if __name__ == "__main__":
    main()
