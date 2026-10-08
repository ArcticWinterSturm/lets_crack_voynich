"""
Does a step along ring 4 of the wheel of f57v tell the seam of hand 1, and does it rest on how the ring is
read? (the trace of FAKTA I75 "ring 4 read two places on tells the seam of hand 1", which the review of
8. 10. 2026 found to rest on reading a word of the ring by its first glyph, and which was measured with the
three hooks of ring 4 read s that the blind readers of I79 read r)

Rule      The last glyph of a word is found on ring 4 among the places that hold one sign; the first glyph
          of the next word is what stands a fixed count of places further (STEPS, either way round).
Readings  Four: what a place with a word gives as output (nothing, or the first glyph of the word, as
          wheel_rotation_search.py reads it), and how the hooks at 24, 137 and 282 degrees are read (s as
          the transliteration has them, or r as the readers of f57v_hook_shapes.py read them).
Score     For a step, the seams the rule tells against the count the two glyphs alone would give, in
          spreads of that count; for a text the greatest score over the steps, so that the choice of the
          step is paid for. Over the six forms of the text the mean of those.
Null      The same with the items of the ring dealt anew among its places (DEALS times, the same dealt
          rings for all six forms, which are one text six times); the text is not touched.

Control   A ring with its items dealt anew is taken for the true one and its rule with the step SHOWN (a
          word read by its first glyph) is planted into the table of seams of hand 1, the text as written:
          of the seams the rule speaks of, a share is moved to what the rule lets follow. WHEELS such
          rings for every share; the rule is seen when the dealt rings do as well in 5 % or less and the
          step found is the planted one.

The text is the paragraphs of hand 1 in all six forms (metrics.STACKS), seams inside a line (hands 2 and 3,
who did not write the wheel, the same way beside it); f and p are one sign, as in wheel_rotation_search.py;
nothing else is merged. This is one cell of the family of I75 counted over under four readings.

After the review of 8. 10. 2026 three readings more, at the end of the output: all six hooks read s; and
a word read by its first glyph but for teodar, which gives nothing (with the hooks either way). They were
tried by the review first; here they have a run.

Predicted before the first run: with a word read by its first glyph and the hooks as the transliteration
has them the dealt rings do as well in about 2 % (as I75 and the review have it); with outputs from single
signs alone in 10 to 30 % (the review has 17 %); with the hooks read r neither reading is under 5 %.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/wheel_ring4_step.py > wheel_ring4_step_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import numpy as np
import f57v_turntable as wheel
import f66r_wheel_match as match
from f57v_reading import joined
from theory_page_figures import code

RING = "prstenec4"
HAND = "1"
OTHERS = ("2", "3")
HOOKS = (24, 137, 282)
STEPS = tuple(step for step in range(-17, 18) if step)
DEALS = 2000
WHEELS = 10
SHARES = (0.0, 0.02, 0.05, 0.1, 0.2)
DEALS_CONTROL = 500
SHOWN = 2
SILENT = ("t", "e", "o", "d", "a", "r")
MERGED = {"p": "f"}

Token = tuple[str, ...]


def main() -> None:
    ring = joined(wheel.ring_items())[RING]
    texts = {form: seams_of(corpus.lines(layers, kind="P", hands=HAND)) for form, layers in metrics.STACKS.items()}
    generator = np.random.default_rng(0)

    print("### Čtvrtý prstenec, jak se čte\n")
    print("| čtení háčků | položky |")
    print("|---|---|")
    for hooks, said in ((False, "jako v přepisu"), (True, "háčky na 24°, 137° a 282° jako `r`")):
        print(f"| {said} | " + " ".join(code("".join(piece)) for piece in read(ring, hooks)) + " |")
    print()

    print("### Krok po čtvrtém prstenci a šev ruky 1\n")
    print("| výstup ze slova prstence | háčky | " + " | ".join(texts) + " | průměr přes podoby | zamíchané prstence s průměrem stejným nebo větším |")
    print("|---|---|" + "---|" * len(texts) + "---|---|")
    shown = []
    for words, said_words in ((True, "první glyf slova"), (False, "žádný")):
        for hooks, said_hooks in ((False, "jako v přepisu"), (True, "jako `r`")):
            pieces = read(ring, hooks)
            cells, best, dealt = [], [], np.zeros(DEALS)
            orders = [generator.permutation(len(pieces)) for _ in range(DEALS)]
            for form, (table, glyphs) in texts.items():
                scores = scores_of(pieces, table, glyphs, words)
                seen = scores.max()
                others = np.array([scores_of([pieces[place] for place in order], table, glyphs, words).max() for order in orders])
                cells.append(f"{czech(seen, 2)} (krok {STEPS[int(scores.argmax())]:+d}; {czech((others >= seen).mean() * 100, 1)} %)")
                best.append(seen)
                dealt += others
                if form == "written":
                    shown.append((said_words, said_hooks, pieces, table, glyphs, words))
            mean = sum(best) / len(best)
            print(f"| {said_words} | {said_hooks} | " + " | ".join(cells) + f" | {czech(mean, 2)} | {czech((dealt / len(texts) >= mean).mean() * 100, 2)} % |")
    print()
    print("V políčku: největší skóre přes kroky, krok, při kterém vyšlo, a podíl zamíchaných prstenců se stejným nebo větším největším skóre.\n")

    control(texts["written"], read(ring, False), generator)

    print("### Totéž pro ruce, které kolo nepsaly\n")
    print("| ruka | výstup ze slova prstence | háčky | průměr největšího skóre přes podoby | zamíchané prstence s průměrem stejným nebo větším | krok v textu, jak je psán |")
    print("|---|---|---|---|---|---|")
    for hand in OTHERS:
        other = {form: seams_of(corpus.lines(layers, kind="P", hands=hand)) for form, layers in metrics.STACKS.items()}
        for words, said_words in ((True, "první glyf slova"), (False, "žádný")):
            for hooks, said_hooks in ((False, "jako v přepisu"), (True, "jako `r`")):
                pieces = read(ring, hooks)
                orders = [generator.permutation(len(pieces)) for _ in range(DEALS)]
                seen = [scores_of(pieces, table, glyphs, words) for table, glyphs in other.values()]
                dealt = np.array([[scores_of([pieces[place] for place in order], table, glyphs, words).max() for order in orders] for table, glyphs in other.values()]).mean(axis=0)
                mean = sum(scores.max() for scores in seen) / len(seen)
                print(f"| {hand} | {said_words} | {said_hooks} | {czech(mean, 2)} | {czech((dealt >= mean).mean() * 100, 2)} % | {STEPS[int(seen[0].argmax())]:+d} |")
    print()

    print(f"### Krok {SHOWN:+d} v textu, jak je psán: co pravidlo říká a kolikrát to sedí\n")
    print("| výstup ze slova prstence | háčky | švů, o kterých pravidlo mluví | sedí | čekáno z četností | co nese nejvíc |")
    print("|---|---|---|---|---|---|")
    for said_words, said_hooks, pieces, table, glyphs, words in shown:
        pairs = rule(pieces, SHOWN, words)
        hits, expected, spoken, carried = 0.0, 0.0, 0.0, []
        firsts = table.sum(axis=0) / table.sum()
        for last, outputs in pairs.items():
            if last not in glyphs:
                continue

            row = table[glyphs[last]]
            spoken += row.sum()
            for first in outputs:
                if first in glyphs:
                    hits += row[glyphs[first]]
                    expected += row.sum() * firsts[glyphs[first]]
                    carried.append((row[glyphs[first]] - row.sum() * firsts[glyphs[first]], f"{code(last)}→{code(first)} {row[glyphs[first]]:.0f} / {czech(row.sum() * firsts[glyphs[first]], 1)}"))
        print(f"| {said_words} | {said_hooks} | {spoken:.0f} | {hits:.0f} | {czech(expected, 1)} | {', '.join(text for _, text in sorted(carried, reverse=True)[:4])} |")
        if said_words == "první glyf slova" and said_hooks == "jako v přepisu":
            excess = f"Všech švů ruky 1 v textu, jak je psán, je {table.sum():.0f}; pravidlo s krokem {SHOWN:+d} jich říká o {hits - expected:.0f} víc, než dají četnosti, tedy {czech((hits - expected) / table.sum() * 100, 1)} % švů."
    print()
    print(excess + "\n")

    print("### Další čtení, přidaná po recenzi\n")
    print("| výstup ze slova prstence | háčky | průměr největšího skóre přes podoby | zamíchané prstence s průměrem stejným nebo větším | krok v textu, jak je psán |")
    print("|---|---|---|---|---|")
    for said_words, said_hooks, hooks, silent in (
        ("první glyf slova", "všechny samostatné `r` i háčky jako `s`", "s", ()),
        ("první glyf slova, jen `teodar` nedává nic", "jako v přepisu", False, SILENT),
        ("první glyf slova, jen `teodar` nedává nic", "tři `s` jako `r`", True, SILENT),
    ):
        pieces = read(ring, hooks)
        orders = [generator.permutation(len(pieces)) for _ in range(DEALS)]
        seen = [scores_of(pieces, table, glyphs, True, silent) for table, glyphs in texts.values()]
        dealt = np.array([[scores_of([pieces[place] for place in order], table, glyphs, True, silent).max() for order in orders] for table, glyphs in texts.values()]).mean(axis=0)
        mean = sum(scores.max() for scores in seen) / len(seen)
        print(f"| {said_words} | {said_hooks} | {czech(mean, 2)} | {czech((dealt >= mean).mean() * 100, 2)} % | {STEPS[int(seen[0].argmax())]:+d} |")


def control(text: tuple[np.ndarray, dict[str, int]], pieces: list[Token], generator: np.random.Generator) -> None:
    table, glyphs = text
    print(f"### Kontrola: zasazený krok {SHOWN:+d} po zamíchaném prstenci, text ruky 1, jak je psán\n")
    print("| podíl švů, o kterých pravidlo mluví, přesunutý podle pravidla | to je podíl všech švů | zamíchané prstence stejně nebo líp, medián přes kola | nejméně až nejvíc | kol, kde je pravidlo vidět |")
    print("|---|---|---|---|---|")
    wheels = [[pieces[place] for place in generator.permutation(len(pieces))] for _ in range(WHEELS)]
    for share in SHARES:
        found, seen_at, of_all = [], 0, []
        for true in wheels:
            said = rule(true, SHOWN, True)
            changed, moved = planted(table, glyphs, said, share)
            of_all.append(moved / table.sum())
            scores = scores_of(true, changed, glyphs, True)
            others = np.array([scores_of([true[place] for place in generator.permutation(len(true))], changed, glyphs, True).max() for _ in range(DEALS_CONTROL)])
            rare = (others >= scores.max()).mean()
            found.append(rare)
            seen_at += rare <= 0.05 and STEPS[int(scores.argmax())] == SHOWN
        print(f"| {czech(share * 100, 0)} % | {czech(float(np.mean(of_all)) * 100, 1)} % | {czech(float(np.median(found)) * 100, 1)} % | {czech(min(found) * 100, 1)} až {czech(max(found) * 100, 1)} % | {seen_at} z {WHEELS} |")
    print()


def planted(table: np.ndarray, glyphs: dict[str, int], said: dict[str, set[str]], share: float) -> tuple[np.ndarray, float]:
    """
    The table of seams with a share of the seams after every sign the rule speaks of moved to the first
    glyphs the rule lets follow, and how many seams were moved.
    """
    changed = table.copy()
    moved = 0.0
    for last, outputs in said.items():
        places = [glyphs[first] for first in outputs if first in glyphs]
        if last not in glyphs or not places:
            continue

        row = changed[glyphs[last]]
        taken = row * share
        row -= taken
        row[places] += taken.sum() / len(places)
        moved += taken.sum()
    return changed, moved


def read(ring: list, hooks: bool | str) -> list[Token]:
    """
    The items of the ring as pieces: one sign, a numbered sign, or the glyphs of a word; with hooks the
    three items the transliteration reads s are r, and with hooks "s" every r standing alone is s.
    """
    pieces = []
    for item in ring:
        piece = match.token(item[0])
        if hooks is True and piece == ("s",) and round(match.middle(item)) in HOOKS:
            piece = ("r",)
        if hooks == "s" and piece == ("r",):
            piece = ("s",)
        pieces.append(tuple(MERGED.get(glyph, glyph) for glyph in piece))
    return pieces


def seams_of(lines: list[list[Token]]) -> tuple[np.ndarray, dict[str, int]]:
    """
    The table of seams of the text (last glyph of a word by first glyph of the next, inside a line) and the
    place of every glyph in it.
    """
    pairs = [(MERGED.get(first[-1], first[-1]), MERGED.get(second[0], second[0])) for line in lines for first, second in zip(line, line[1:])]
    glyphs = {glyph: place for place, glyph in enumerate(sorted({glyph for pair in pairs for glyph in pair}))}
    table = np.zeros((len(glyphs), len(glyphs)))
    for last, first in pairs:
        table[glyphs[last], glyphs[first]] += 1
    return table, glyphs


def rule(pieces: list[Token], step: int, words: bool, silent: Token = ()) -> dict[str, set[str]]:
    """
    What the rule with this step says: for every sign standing alone on the ring the first glyphs it lets
    follow.
    """
    said: dict[str, set[str]] = {}
    for place, piece in enumerate(pieces):
        if len(piece) != 1:
            continue

        output = pieces[(place + step) % len(pieces)]
        if len(output) == 1 or (words and output != silent):
            said.setdefault(piece[0], set()).add(output[0])
    return said


def scores_of(pieces: list[Token], table: np.ndarray, glyphs: dict[str, int], words: bool, silent: Token = ()) -> np.ndarray:
    firsts = table.sum(axis=0) / table.sum()
    lasts = table.sum(axis=1)
    scores = []
    for step in STEPS:
        hits, expected = 0.0, 0.0
        for last, outputs in rule(pieces, step, words, silent).items():
            if last not in glyphs:
                continue

            for first in outputs:
                if first in glyphs:
                    hits += table[glyphs[last], glyphs[first]]
                    expected += lasts[glyphs[last]] * firsts[glyphs[first]]
        scores.append((hits - expected) / np.sqrt(expected) if expected else 0.0)
    return np.array(scores)


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
