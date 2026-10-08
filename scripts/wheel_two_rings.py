"""
Is the seam two rings of the wheel of f57v turned against one another? The narrowed test of the family that
the wide search (wheel_rotation_search.py, I75) could not see below 37 % of the words.

RemoteFox, 8 Oct 2026: "find the letters on the wheel and watch what happens when you rotate it so that
different things line up, say the current sign and the last one of the word before."

Rule      The last glyph of the word before is found on one ring (the row of seventeen marks, ring 2, as it
          stands four times round the wheel, or ring 4); the first glyph of the word is what stands at the
          same angle on the other ring after a turn by phi. Two directions (row -> ring 4, ring 4 -> row),
          two sources of the angle (GEOMETRY: the real angles of the items on the scan; ORDER: every place of
          a ring equally wide), turns every TURN degrees. A sign that stands on a ring several times gives
          several outputs and the rule hits when the true output is one of them; a word of ring 4 gives its
          first glyph and is never an input. Five parts of the family, by what phi is:
            text    one phi for the whole text (720 rules);
            page    one phi for every page, free;
            line    one phi for every line, free (turns every LINE_TURN degrees);
            step    phi is carried as a state: after every word the ring is turned by a fixed number of its
                    places, STEPS, counted from the start of the line or of the page (8 640 rules);
            state   phi is set by the first glyph of the line: that sign, found on the ring that is read or
                    on the ring that tells, is put against a pointer (1 440 rules).
          Rings 1 and 3 are left out so the family stays small.
Measure   text    A rule with one phi is a table last glyph -> first glyphs, so nothing of it can stand above
                  the seam of the text; only the order of the wheel can be asked. For every cell of the seam
                  table (last glyph, first glyph) the surplus over a deal inside the page, in spreads, cut
                  off at +-CAP; the score of a rule is the sum over the cells it gives. Cut off, because the
                  plain sum of surpluses is carried by a few heavy cells of the seam that any wheel catches
                  by chance (that measure, "z", is printed beside it for the planted texts; it is the one of
                  the wide search).
          page    for every page the same cut-off surpluses of its cells, over what the seam table of the
                  whole text gives for the last glyphs of that page; the best turn's sum over the cells it
                  gives, summed over the pages.
          line    for every line the best turn's hits above what the seam table of its page gives, over
                  their spread, summed over the lines; minus the same sum with the first
                  glyphs dealt anew (OWN_DEALS deals on the same wheel), so that wheels can be compared.
          step, state   hits above the hits expected when the first glyphs are dealt anew inside the page and
                  the last glyph before them (so the seam of every page is held exactly), over the square
                  root of those expected hits; the best rule.
Null      Main: the same wheel with its signs dealt anew among the places of their ring (the row: seventeen
          places, the same in all four quarters; ring 4: its items); the text is not touched. The share of
          dealt wheels with a statistic at least as large is the answer and pays for the number of rules.
          Second (line, step, state): the first glyphs dealt anew inside the page and the last glyph before
          them, on the real wheel. order_beyond_seam.seam_shuffle and null_readings.permuted cannot be used
          here: both keep the first and the last glyph of every place, which is all a rule of this family
          reads, so every statistic stays exactly what it was. For text and page the second null changes
          nothing either (it holds the seam table of every page).
Planted   Text of hand PLANTED_HAND (as written) with a rule of the family on the real wheel written into
          5, 10, 20 and 40 % of its words: the word is swapped for a word of the same page that starts as the
          rule says; in KEPT of those places the rule is kept, in the rest the sign of a neighbouring place
          of the ring is written (a slip). Rules named before the run: text row -> ring 4 by geometry 40
          degrees, ring 4 -> row by geometry 130 degrees, row -> ring 4 by order 200 degrees; page and line
          with a random turn each (row -> ring 4, geometry; once with the places scattered over the text and
          once with whole pages or lines written by the wheel); step +1 place of ring 4 a word from the start of
          the line, 40 degrees; state on the row against a pointer at 40 degrees. And the same text with the
          words of every page in a random order, where nothing may be found.
Text      Paragraph text without f57v and f66r, hands 1, 2 and 3 one by one (hand 1 wrote the wheel), six
          forms of the corpus (metrics.STACKS). First lines of paragraphs left out, only words inside a
          line. f and p count as one sign (the ninth place of the row); nothing else is merged.
Predicted (before the first run) The manuscript shows nothing: in no part of the family is the real wheel
          rarer than its dealt copies beyond what 90 cells give by chance (smallest share times 90 above
          5 %), and the second null agrees. The controls: one phi for the text is seen from 10 % of the
          words with the rank measure (not with z) and the turn is named; step and state are seen from 5 %;
          a phi free for every page from 20 %; a phi free for every line not below 40 %, because a line has
          four seams the rule can speak of and 90 turns to fit them. Geometry and order will not differ.
Changed   after the first run, which counted the planted texts only (--controls; kept as
          wheel_two_rings_run_first.txt): the measure of "text" was then the mean rank of a rule's outputs
          per last glyph, and it saw the planted rules later than z did (its ceiling is low: a rule reads
          some seven last glyphs). Fourteen measures were then tried on the same three planted rules, still
          without the manuscript, and the cut-off sum of cell surpluses chosen. Because it was chosen on
          those three rules, four more rules (FRESH: row -> ring 4 by geometry 100 degrees and by order 70
          degrees, ring 4 -> row by geometry 310 degrees and by order 250 degrees) were named before they
          were planted, and the power is read off those. The statistic of "line" got its own deals at the
          same time (the first run showed the plain sum cannot be compared between wheels), "page" got the
          cut-off surpluses in place of hits over their spread, and page and line were planted a second way,
          with whole pages or lines written by the wheel.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/wheel_two_rings.py > wheel_two_rings_run.txt
"""

from __future__ import annotations

import time
import corpus
import random
import metrics
import argparse
import numpy as np
from scipy import sparse
from dataclasses import dataclass
from f66r_wheel_match import czech
from wheel_rotation_search import Ring
from wheel_rotation_search import note
from wheel_rotation_search import as_good
from wheel_rotation_search import cell_of
from wheel_rotation_search import same_word
from threadpoolctl import threadpool_limits
from wheel_rotation_search import read_wheel
from wheel_rotation_search import STACK_NAMES
from wheel_rotation_search import shuffled_pages

WHEELS_TEXT = 2000
WHEELS = 500
WHEELS_STEP = 300
WHEELS_LINE = 80
DEALS = 100
OWN_DEALS = 4
CAP = 3
THREADS = 2
TURN = 2
TURNS = 360 // TURN
LINE_TURN = 4
STEPS = (-3, -2, -1, 1, 2, 3)
HANDS = ("1", "2", "3")
LEFT_OUT = frozenset({"f57v", "f66r"})
SHARES = (0.05, 0.1, 0.2, 0.4)
KEPT = 0.8
SEEN = 0.05
NEAR = 0.7
PLANTED_HAND = "1"
PLANTED_STACK = "written"
ROW = "prstenec2"
FOURTH = "prstenec4"
GEOMETRY = "geometrie"
ORDER = "pořadí"
NAMES = {ROW: "řada", FOURTH: "4. prstenec"}
VARIANTS = ((ROW, FOURTH, GEOMETRY), (FOURTH, ROW, GEOMETRY), (ROW, FOURTH, ORDER), (FOURTH, ROW, ORDER))
COUNTERS = {"at": "od začátku řádku", "run": "od začátku stránky"}
TEXT = "stálé φ pro celý text"
PAGE = "φ volné pro každou stránku"
LINE = "φ volné pro každý řádek"
STEP = "φ jako stav: krok po každém slově"
STATE = "φ nastavené prvním znakem řádku"
PARTS = (TEXT, PAGE, LINE, STEP, STATE)
OTHER = "·"

Word = tuple[str, ...]
Pages = list[list[list[Word]]]


def main() -> None:
    options = argparse.ArgumentParser()
    options.add_argument("--wheels", type=int, default=WHEELS)
    options.add_argument("--wheels-text", type=int, default=WHEELS_TEXT)
    options.add_argument("--wheels-step", type=int, default=WHEELS_STEP)
    options.add_argument("--wheels-line", type=int, default=WHEELS_LINE)
    options.add_argument("--deals", type=int, default=DEALS)
    options.add_argument("--controls", action="store_true", help="only the planted texts, the manuscript is not counted")
    chosen = options.parse_args()
    started = time.time()
    limits = threadpool_limits(limits=THREADS)
    dealer = np.random.default_rng(57)
    rng = random.Random(57)

    rings = read_wheel()
    real = Wheel(rings[ROW].tokens[:17], rings[FOURTH].tokens)
    frame = framed(rings, real)
    show_wheel(real, frame)

    written = {} if chosen.controls else {(hand, stack): pages for hand in HANDS for stack, pages in manuscript(hand).items()}
    texts = [seams_of(f"{hand}|{stack}", pages, frame) for (hand, stack), pages in written.items()]
    controls = planted_texts(manuscript(PLANTED_HAND)[PLANTED_STACK], frame, real, rng)
    every = texts + [control.text for control in controls]
    show_reach(texts, frame, real)
    note(f"texts read and planted in {time.time() - started:.0f} s")

    found = {
        TEXT: over_wheels(Fixed(every, frame), real, frame, chosen.wheels_text, dealer),
        PAGE: over_wheels(ByPage(chosen_for(every, controls, PAGE), frame), real, frame, chosen.wheels, dealer),
        STEP: over_wheels(Stepped(chosen_for(every, controls, STEP), frame), real, frame, chosen.wheels_step, dealer),
        STATE: over_wheels(ByState(chosen_for(every, controls, STATE), frame), real, frame, chosen.wheels, dealer),
        LINE: over_wheels(ByLine(chosen_for(every, controls, LINE), frame), real, frame, chosen.wheels_line, dealer),
    }
    note(f"wheels done in {time.time() - started:.0f} s")
    dealt = {part: over_deals(found[part], real, frame, chosen.deals, dealer) for part in (LINE, STEP, STATE)}
    note(f"deals done in {time.time() - started:.0f} s")

    show_controls(controls, found, dealt, frame)
    if texts:
        show_manuscript(texts, found, dealt)
    limits.restore_original_limits()
    note(f"all done in {time.time() - started:.0f} s")


def framed(rings: dict[str, Ring], real: Wheel) -> Frame:
    """
    Everything about the wheel that does not depend on which sign stands where: for every variant and turn
    the place of the telling ring that stands against every place of the ring that is read, and the angle of
    every place in steps of TURN.
    """
    signs = tuple(sorted({token[0] for token in real.row + real.fourth if len(token) == 1 and not token[0].isdigit()})) + (OTHER,)
    turns = np.arange(0, 360, TURN)
    tables, angles = [], []
    for read, told, source in VARIANTS:
        one, other = (rings[read], rings[told]) if source == GEOMETRY else (even(rings[read]), even(rings[told]))
        tables.append(cell_of(other, one.middles[None, :] - turns[:, None]))
        angles.append((np.rint(one.middles / TURN).astype(int) % TURNS, np.rint(other.middles / TURN).astype(int) % TURNS))

    sizes = {ROW: len(rings[ROW].tokens), FOURTH: len(rings[FOURTH].tokens)}
    offsets = {(step, size): np.rint(step * np.arange(size) * 360 / size / TURN).astype(int) % TURNS for step in STEPS for size in sizes.values()}
    return Frame(signs, {sign: place for place, sign in enumerate(signs[:-1])}, tables, angles, sizes, offsets)


def even(ring: Ring) -> Ring:
    """
    The ring by order only: every place equally wide.
    """
    size = len(ring.tokens)
    edges = np.arange(size) * 360 / size
    return Ring(ring.name, ring.tokens, edges + 180 / size, edges)


def show_wheel(real: Wheel, frame: Frame) -> None:
    masks = turn_masks(labelled(real, frame), frame)
    distinct = len({mask.tobytes() for mask in masks.reshape(-1, masks.shape[2] * masks.shape[3]) if mask.any()})
    print("# Je šev dva prstence kola pootočené proti sobě? Zúžený test\n")
    print("## Kolo a rodina pravidel\n")
    print(f"- **řada** (17 míst, čtyřikrát dokola, {frame.sizes[ROW]} míst prstence): " + " ".join(f"`{''.join(token)}`" for token in real.row))
    print(f"- **4. prstenec** ({frame.sizes[FOURTH]} míst): " + " ".join(f"`{''.join(token)}`" for token in real.fourth))
    print(f"\n`f` a `p` jsou jeden znak (`p`). Znaky, které pravidlo čte a dává: {' '.join(f'`{sign}`' for sign in frame.signs[:-1])}.\n")
    print("| část rodiny | pravidel | nula |")
    print("|---|---|---|")
    print(f"| {TEXT} | {masks.shape[0] * TURNS} (2 směry × 2 zdroje úhlu × {TURNS} pootočení; různých tabulek na skutečném kole {distinct}) | zamíchané kolo |")
    print(f"| {PAGE} | {masks.shape[0]} × {TURNS} pootočení pro každou stránku | zamíchané kolo |")
    print(f"| {LINE} | {masks.shape[0]} × {360 // LINE_TURN} pootočení pro každý řádek | výstupy rozdané znovu; zamíchané kolo |")
    print(f"| {STEP} | {masks.shape[0] * len(COUNTERS) * len(STEPS) * TURNS} (× {len(COUNTERS)} počítání × {len(STEPS)} kroků) | zamíchané kolo; výstupy rozdané znovu |")
    print(f"| {STATE} | {masks.shape[0] * 2 * TURNS} (× 2 prstence, na kterých se znak řádku hledá) | zamíchané kolo; výstupy rozdané znovu |")
    print()


def manuscript(hand: str) -> dict[str, Pages]:
    """
    The paragraph text of the hand in every form of the corpus, as pages of lines of words; the first line of
    every paragraph and the leaves of LEFT_OUT left out.
    """
    paragraphs = corpus.paragraph_tokens(hands=hand)
    out = {}
    for stack, layers in metrics.STACKS.items():
        pages: dict[str, list[list[Word]]] = {}
        for paragraph in paragraphs:
            for line in paragraph[1:]:
                words = [same_word(word) for token in line for word in corpus.words_of(token, layers)]
                if words and line[0].page not in LEFT_OUT:
                    pages.setdefault(line[0].page, []).append(words)
        out[stack] = list(pages.values())

    return out


def seams_of(name: str, pages: Pages, frame: Frame) -> Text:
    """
    Every word that has a word before it in its line: its page, its line, its place in the line, the number
    of words written on the page before it, the first glyph of its line, the last glyph of the word before
    and its own first glyph.
    """
    other = len(frame.signs) - 1
    rows, line_number = [], 0
    for number, page in enumerate(pages):
        run = 0
        for line in page:
            for at in range(1, len(line)):
                rows.append((number, line_number, at, run + at, frame.index.get(line[0][0], other), frame.index.get(line[at - 1][-1], other), frame.index.get(line[at][0], other)))
            run += len(line)
            line_number += 1

    page, line, at, run, state, last, first = np.array(rows, dtype=np.int64).T
    return Text(name, page, line, at, run, state, last, first)


def planted_texts(pages: Pages, frame: Frame, real: Wheel, rng: random.Random) -> list[Control]:
    drawn = np.random.default_rng(40).integers(0, TURNS, 20000)
    plans = (
        Plan(TEXT, 0, 40 // TURN),
        Plan(TEXT, 1, 130 // TURN),
        Plan(TEXT, 2, 200 // TURN),
        Plan(TEXT, 0, 100 // TURN, fresh=True),
        Plan(TEXT, 1, 310 // TURN, fresh=True),
        Plan(TEXT, 3, 250 // TURN, fresh=True),
        Plan(TEXT, 2, 70 // TURN, fresh=True),
        Plan(PAGE, 0, 0, drawn=drawn),
        Plan(PAGE, 0, 0, drawn=drawn, whole=True),
        Plan(LINE, 0, 0, drawn=drawn),
        Plan(LINE, 0, 0, drawn=drawn, whole=True),
        Plan(STEP, 0, 40 // TURN, step=1),
        Plan(STATE, 0, 40 // TURN),
    )
    labels = labelled(real, frame)
    controls = []
    for plan in plans:
        _, _, _, usable, places = rewritten(pages, plan, 0.0, frame, labels, rng)
        for share in SHARES:
            made, swapped, kept, _, _ = rewritten(pages, plan, min(1.0, share * places / usable), frame, labels, rng)
            controls.append(Control(seams_of(f"{rule_name(plan)} ({czech(share * 100, 0)} %)", made, frame), plan, share, swapped / places, kept / places, usable / places))

    shuffled = seams_of("zamíchaný text", shuffled_pages(pages, rng), frame)
    return controls + [Control(shuffled, Plan(part, 0, 0), 0.0, 0.0, 0.0, 0.0) for part in PARTS]


def rewritten(pages: Pages, plan: Plan, chance: float, frame: Frame, labels: Labels, rng: random.Random) -> tuple[Pages, int, int, int, int]:
    """
    The text with the rule written into it: at every place where the rule gives a sign that starts a word of
    the page, with the given chance, the word is swapped for such a word (KEPT of the times) or for a word
    starting with the sign of a neighbouring place of the telling ring (a slip). A plan marked whole takes the
    chance once for a page or a line and then writes every place of it by the rule. Returns the text, the words
    swapped, those swapped as the rule says, the places where the rule could be used, and all places.
    """
    read, told, _ = VARIANTS[plan.variant]
    table, marks, given = frame.tables[plan.variant], labels.read[read], labels.told[told]
    out, swapped, kept, usable, places, line_number = [], 0, 0, 0, 0, 0
    written = False
    for number, page in enumerate(pages):
        if plan.part == PAGE:
            written = rng.random() < chance
        starting: dict[int, list[Word]] = {}
        for line in page:
            for word in line:
                starting.setdefault(frame.index.get(word[0], -2), []).append(word)

        made = []
        for line in page:
            if plan.part == LINE:
                written = rng.random() < chance
            new = [line[0]]
            for at in range(1, len(line)):
                word = line[at]
                places += 1
                turns = turns_of(plan, number, line_number, at, frame.index.get(line[0][0], -2), frame, labels)
                slots = np.flatnonzero(marks == frame.index.get(new[-1][-1], -2))
                cells = [int(table[turn, slot]) for turn in turns for slot in slots]
                true = [int(given[cell]) for cell in cells if given[cell] in starting]
                usable += bool(true)
                if true and (written if plan.whole else rng.random() < chance):
                    slips = [int(given[(cell + side) % len(given)]) for cell in cells for side in (-1, 1) if given[(cell + side) % len(given)] in starting]
                    follows = rng.random() < KEPT
                    if follows or slips:
                        word = rng.choice(starting[rng.choice(true if follows else slips)])
                        swapped += 1
                        kept += follows
                new.append(word)
            made.append(new)
            line_number += 1
        out.append(made)

    return out, swapped, kept, usable, places


def turns_of(plan: Plan, page: int, line: int, at: int, state: int, frame: Frame, labels: Labels) -> list[int]:
    """
    The turns at which the rule of the plan reads this place of the text.
    """
    read, told, _ = VARIANTS[plan.variant]
    if plan.part == TEXT:
        return [plan.turn]

    if plan.part == PAGE:
        return [int(plan.drawn[page])]

    if plan.part == LINE:
        return [int(plan.drawn[line])]

    if plan.part == STEP:
        size = frame.sizes[told]
        return [int(plan.turn + frame.offsets[plan.step, size][at % size]) % TURNS]

    return [int(plan.turn + frame.angles[plan.variant][0][slot]) % TURNS for slot in np.flatnonzero(labels.read[read] == state)]


def rule_name(plan: Plan) -> str:
    read, told, source = VARIANTS[plan.variant]
    base = f"{NAMES[read]} → {NAMES[told]}, {source}"
    if plan.part == TEXT:
        return f"{TEXT}: {base}, {plan.turn * TURN}°"

    if plan.part in (PAGE, LINE):
        unit = "stránky" if plan.part == PAGE else "řádky"
        return f"{plan.part}: {base}" + (f", psané jsou celé {unit}" if plan.whole else ", místa rozptýlená po textu")

    if plan.part == STEP:
        return f"{STEP}: {base}, {plan.step:+d} míst {COUNTERS[plan.counter]}, na začátku {plan.turn * TURN}°"

    return f"{STATE}: {base}, znak řádku na: {NAMES[told if plan.on_told else read]}, ukazatel na {plan.turn * TURN}°"


def chosen_for(every: list[Text], controls: list[Control], part: str) -> list[Text]:
    """
    The texts a part of the family is counted on: the manuscript and the texts planted for that part.
    """
    planted = {id(control.text) for control in controls}
    own = {id(control.text) for control in controls if control.plan.part == part}
    return [text for text in every if id(text) not in planted or id(text) in own]


def show_reach(texts: list[Text], frame: Frame, real: Wheel) -> None:
    if not texts:
        return

    labels = labelled(real, frame)
    on_row = np.isin(np.arange(len(frame.signs)), labels.read[ROW])
    on_fourth = np.isin(np.arange(len(frame.signs)), labels.read[FOURTH])
    told_fourth = np.isin(np.arange(len(frame.signs)), labels.told[FOURTH])
    print("## Na kolika místech textu se pravidlo dá uplatnit\n")
    print("Švy uvnitř řádku. Podíl švů, kde poslední znak stojí na prstenci, který se čte, a první znak na prstenci, který říká.\n")
    print("| ruka | podoba textu | švů | řada → 4. prstenec | 4. prstenec → řada |")
    print("|---|---|---|---|---|")
    for text in texts:
        hand, stack = text.name.split("|")
        print(f"| {hand} | {STACK_NAMES[stack]} | {len(text.last)} | {czech(100 * np.mean(on_row[text.last] & told_fourth[text.first]), 0)} % | {czech(100 * np.mean(on_fourth[text.last] & on_row[text.first]), 0)} % |")
    print()


def over_wheels(part: Part, real: Wheel, frame: Frame, wheels: int, dealer: np.random.Generator) -> Found:
    """
    The statistic of the part on the real wheel (row 0) and on wheels with their signs dealt anew, for every
    text and variant of the rule.
    """
    started = time.time()
    best = np.zeros((wheels + 1, len(part.texts), len(VARIANTS)))
    named: list[list[str]] = []
    other = np.zeros_like(best)
    for turn in range(wheels + 1):
        labels = labelled(real if turn == 0 else dealt_anew(real, dealer), frame)
        masks = turn_masks(labels, frame)
        best[turn], names, extra = part.measured(masks, labels, turn == 0)
        if extra is not None:
            other[turn] = extra
        if turn == 0:
            named = names
    note(f"{type(part).__name__}: {wheels} wheels, {len(part.texts)} texts, {time.time() - started:.0f} s")
    return Found(part, best, named, other)


def over_deals(found: Found, real: Wheel, frame: Frame, deals: int, dealer: np.random.Generator) -> np.ndarray:
    """
    The statistic on the real wheel with the first glyphs of the text dealt anew inside the page and the last
    glyph before them; row 0 is the text itself.
    """
    started = time.time()
    part = found.part
    labels = labelled(real, frame)
    masks = turn_masks(labels, frame)
    best = np.zeros((deals + 1, len(part.texts)))
    part.dealing = True
    part.kept = {}
    for deal in range(deals + 1):
        if deal:
            part.deal(dealer)
        best[deal] = part.measured(masks, labels, False)[0].max(axis=1)

    part.restore()
    part.dealing = False
    note(f"{type(part).__name__}: {deals} deals, {time.time() - started:.0f} s")
    return best


def dealt_anew(wheel: Wheel, dealer: np.random.Generator) -> Wheel:
    return Wheel([wheel.row[place] for place in dealer.permutation(len(wheel.row))], [wheel.fourth[place] for place in dealer.permutation(len(wheel.fourth))])


def labelled(wheel: Wheel, frame: Frame) -> Labels:
    """
    For every place of both rings the sign it is as an input (single letters only) and the sign it gives as
    an output (a word gives its first glyph); -1 where it is neither.
    """
    row = np.array([frame.index.get(token[0], -1) for token in wheel.row] * 4)
    fourth = np.array([frame.index.get(token[0], -1) for token in wheel.fourth])
    single = np.array([len(token) == 1 for token in wheel.fourth])
    return Labels({ROW: row, FOURTH: np.where(single, fourth, -1)}, {ROW: row, FOURTH: fourth})


def turn_masks(labels: Labels, frame: Frame) -> np.ndarray:
    """
    For every variant and turn which first glyphs the rule gives after which last glyph.
    """
    size = len(frame.signs)
    out = np.zeros((len(VARIANTS), TURNS, size, size), bool)
    for number, (read, told, _) in enumerate(VARIANTS):
        given = labels.told[told][frame.tables[number]]
        marks = np.broadcast_to(labels.read[read], given.shape)
        turn = np.broadcast_to(np.arange(TURNS)[:, None], given.shape)
        good = (marks >= 0) & (given >= 0)
        out[number, turn[good], marks[good], given[good]] = True

    return out


def page_tables(text: Text, size: int) -> np.ndarray:
    """
    For every page how often every first glyph follows every last glyph.
    """
    pages = text.page.max() + 1
    return np.bincount((text.page * size + text.last) * size + text.first, minlength=pages * size * size).reshape(pages, size, size).astype(np.float32)


def held(text: Text, context: np.ndarray, contexts: int, size: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    How often every first glyph follows every last glyph in every context (a state of the wheel), how often
    it would with the first glyphs dealt anew inside the page and the last glyph, and the number of places of
    every context and last glyph.
    """
    pages = text.page.max() + 1
    seen = seen_in(text, context, contexts, size)
    by_context = np.bincount((text.page * contexts + context) * size + text.last, minlength=pages * contexts * size).reshape(pages, contexts, size)
    by_page = page_tables(text, size)
    shares = by_page / np.maximum(by_page.sum(axis=2, keepdims=True), 1)
    expected = np.einsum("pci,pio->cio", by_context.astype(np.float32), shares)
    return seen, expected, np.maximum(seen.sum(axis=2), 1)


def seen_in(text: Text, context: np.ndarray, contexts: int, size: int) -> np.ndarray:
    return np.bincount((context * size + text.last) * size + text.first, minlength=contexts * size * size).reshape(contexts, size, size).astype(np.float32)


def spread_of(expected: np.ndarray, sizes: np.ndarray, given: np.ndarray) -> np.ndarray:
    """
    The spread of the hits of every rule in every group of contexts: with e hits expected among the n places
    of a context and last glyph, e (1 - e / n), summed over the last glyphs.

    Args:
        expected: (groups, last glyphs, first glyphs), the expected counts.
        sizes: (groups, last glyphs), the places.
        given: (rules, last glyphs, first glyphs), what every rule gives.

    Returns:
        (groups, rules).
    """
    hits = np.matmul(np.ascontiguousarray(expected.transpose(1, 0, 2)), np.ascontiguousarray(given.transpose(1, 2, 0)))
    return (hits * (1 - hits / sizes.T[:, :, None])).sum(axis=0)


def show_controls(controls: list[Control], found: dict[str, Found], dealt: dict[str, np.ndarray], frame: Frame) -> None:
    print("## Kontrola se známou odpovědí\n")
    print(f"Text ruky {PLANTED_HAND} ({STACK_NAMES[PLANTED_STACK]}), do kterého je pravidlo rodiny na skutečném kole vepsané: slovo je vyměněné za slovo téže stránky, které začíná tak, jak pravidlo říká ({czech(KEPT * 100, 0)} % vyměněných), nebo znakem sousedního místa prstence (přepsání). „Vidí“ znamená: zamíchaných kol se stejnou nebo větší statistikou je nejvýš {czech(SEEN * 100, 0)} % a nejlepší nalezené pravidlo je to zasazené (kde pravidlo má parametr).\n")
    print("| zasazené pravidlo | cíl: podíl slov | vyměněných slov (podle pravidla; použitelných míst) | nejlepší nalezené pravidlo | trefa | statistika | zamíchaná kola stejně nebo líp | výstupy rozdané znovu stejně nebo líp | vidí |")
    print("|---|---|---|---|---|---|---|---|---|")
    for control in controls:
        part = found[control.plan.part]
        column = next(place for place, text in enumerate(part.part.texts) if text is control.text)
        best = part.best[:, column].max(axis=1)
        among = np.mean(best[1:] >= best[0])
        again = dealt[control.plan.part][:, column] if control.plan.part in dealt else None
        second = "–" if again is None else rarity(again)
        hit = "–" if not control.share or control.plan.part in (PAGE, LINE) else "ano" if part.part.same(part, column, control.plan) else "ne"
        seen = "–" if not control.share else "ano" if among <= SEEN and hit != "ne" else "ne"
        label = rule_name(control.plan) + (" (odložené pravidlo)" if control.plan.fresh else "") if control.share else f"žádné (zamíchaný text): {control.plan.part}"
        print(f"| {label} | {czech(control.share * 100, 0)} % | {czech(control.swapped * 100, 1)} % ({czech(control.kept * 100, 1)} %; {czech(control.usable * 100, 0)} %) | {part.named[column][int(part.best[0, column].argmax())]} | {hit} | {czech(best[0], 2)} | {rarity(best)} | {second} | {seen} |")
    print()

    fixed = found[TEXT]
    print(f"### {TEXT}: oříznuté odchylky políček proti součtu odchylek\n")
    print(f"Totéž hledání dvěma mírami. „z“ je míra širokého hledání (zásahy mínus čekané, děleno rozptylem); „oříznuté“ je míra tohoto testu (odchylka každého políčka tabulky švu oříznutá na ±{CAP}, součet přes políčka pravidla). Odložená pravidla nebyla u výběru míry.\n")
    print("| zasazené pravidlo | vyměněných slov | oříznuté: zamíchaná kola stejně nebo líp | oříznuté: trefa | z: zamíchaná kola stejně nebo líp | z: trefa |")
    print("|---|---|---|---|---|---|")
    for control in controls:
        if control.plan.part != TEXT:
            continue

        column = next(place for place, text in enumerate(fixed.part.texts) if text is control.text)
        by_z = fixed.other[:, column].max(axis=1)
        hit = "–" if not control.share else "ano" if fixed.part.same(fixed, column, control.plan) else "ne"
        hit_z = "–" if not control.share else "ano" if fixed.part.same_by_z(column, control.plan) else "ne"
        label = rule_name(control.plan) + (" (odložené pravidlo)" if control.plan.fresh else "") if control.share else "žádné (zamíchaný text)"
        print(f"| {label} | {czech(control.swapped * 100, 1)} % | {rarity(fixed.best[:, column].max(axis=1))} | {hit} | {rarity(by_z)} | {hit_z} |")
    print()


def rarity(best: np.ndarray) -> str:
    share = np.mean(best[1:] >= best[0])
    return f"pod {czech(100 / (len(best) - 1), 1)} %" if share == 0 else f"{czech(share * 100, 1)} %"


def show_manuscript(texts: list[Text], found: dict[str, Found], dealt: dict[str, np.ndarray]) -> None:
    """
    For every part of the family, hand and form of the text: the share of dealt wheels (and of deals of the
    first glyphs) with a statistic at least as large; the hand over its six forms; the best rule; and the
    smallest share times the number of cells.
    """
    stacks = list(STACK_NAMES)
    print("## Rukopis\n")
    print("V každém políčku: kolik procent kol se znaky rozdanými znovu má statistiku stejnou nebo větší než skutečné kolo (malé číslo = skutečné pořadí je zvláštní). Šest čísel je šest podob textu: " + " / ".join(STACK_NAMES.values()) + ". „Průměr šesti podob“ je vedle podílu zamíchaných kol, která mají týž průměr stejný nebo menší.\n")
    print("| část rodiny | kol | ruka 1 | ruka 2 | ruka 3 | průměr šesti podob: ruka 1 | ruka 2 | ruka 3 |")
    print("|---|---|---|---|---|---|---|---|")
    smallest: list[tuple[float, str, str, int, bool]] = []
    for name in PARTS:
        part = found[name]
        best = part.best.max(axis=2)
        among = as_good(best)
        wheels = len(best) - 1
        cells, means = [], []
        for hand in HANDS:
            own = [place for stack in stacks for place, text in enumerate(part.part.texts) if text.name == f"{hand}|{stack}"]
            cells.append(" / ".join(czech(among[0, place] * 100, 1 if wheels >= 1000 else 0) for place in own))
            mean = among[:, own].mean(axis=1)
            means.append(f"{czech(mean[0] * 100, 0)} % ({czech(np.mean(mean[1:] <= mean[0]) * 100, 1)} %)")
            smallest += [(float(among[0, place]), name, part.part.texts[place].name, wheels, False) for place in own]
        print(f"| {name} | {wheels} | " + " | ".join(cells) + " | " + " | ".join(means) + " |")
    print()

    print("### Geometrie proti pořadí\n")
    print("Totéž, ale jen pravidla s úhlem ze skutečné geometrie, a jen pravidla s úhlem z pořadí míst (průměr šesti podob každé ruky; ruka 1 / 2 / 3).\n")
    print("| část rodiny | geometrie | pořadí |")
    print("|---|---|---|")
    for name in PARTS:
        part = found[name]
        cells = []
        for source in (GEOMETRY, ORDER):
            own_variants = [place for place, variant in enumerate(VARIANTS) if variant[2] == source]
            among = as_good(part.best[:, :, own_variants].max(axis=2))
            cells.append(" / ".join(czech(100 * np.mean([among[0, place] for place, text in enumerate(part.part.texts) if text.name.startswith(hand + "|")]), 0) for hand in HANDS) + " %")
        print(f"| {name} | " + " | ".join(cells) + " |")
    print()

    print("### Druhá nula: první znaky rozdané znovu uvnitř stránky a posledního znaku před nimi\n")
    print(f"Skutečné kolo, {len(next(iter(dealt.values()))) - 1} rozdání. Procento rozdání se statistikou stejnou nebo větší; u částí „{TEXT}“ a „{PAGE}“ tahle nula statistiku nemění.\n")
    print("| část rodiny | ruka 1 | ruka 2 | ruka 3 |")
    print("|---|---|---|---|")
    for name, best in dealt.items():
        part = found[name]
        cells = []
        for hand in HANDS:
            own = [place for stack in stacks for place, text in enumerate(part.part.texts) if text.name == f"{hand}|{stack}"]
            cells.append(" / ".join(czech(np.mean(best[1:, place] >= best[0, place]) * 100, 0) for place in own))
            smallest += [(float(np.mean(best[1:, place] >= best[0, place])), name, part.part.texts[place].name, len(best) - 1, True) for place in own]
        print(f"| {name} | " + " | ".join(cells) + " |")
    print()

    print("### Nejlepší pravidlo skutečného kola\n")
    for name in (TEXT, STEP, STATE):
        part = found[name]
        print(f"**{name}** (statistika v závorce):\n")
        for place, text in enumerate(part.part.texts):
            if "|" in text.name:
                hand, stack = text.name.split("|")
                variant = int(part.best[0, place].argmax())
                print(f"- ruka {hand}, {STACK_NAMES[stack]}: {part.named[place][variant]} ({czech(part.best[0, place, variant], 2)})")
        print()

    print("### Kolik se zkoušelo\n")
    for label, second in (("Hlavní nula (kolo se znaky rozdanými znovu)", False), ("Druhá nula (první znaky textu rozdané znovu, skutečné kolo)", True)):
        cells = sorted(cell for cell in smallest if cell[4] == second)
        rare = sum(1 for cell in cells if cell[0] < SEEN)
        print(f"- **{label}:** políček (část rodiny × ruka × podoba textu) {len(cells)}; pod {czech(SEEN * 100, 0)} % jich je {rare} (náhodou by jich bylo asi {czech(len(cells) * SEEN, 1)}). Nejmenší krát počet políček: {times(cells[0], len(cells))}. Pět nejmenších: " + "; ".join(shown(cell) for cell in cells[:5]) + ".")
    print()


def shown(cell: tuple[float, str, str, int, bool]) -> str:
    share, name, text, draws, _ = cell
    hand, stack = text.split("|")
    return f"{'' if share else 'méně než '}{czech(max(share, 1 / draws) * 100, 2)} % ({name}; ruka {hand}, {STACK_NAMES[stack]}; {draws} rozdání)"


def times(cell: tuple[float, str, str, int, bool], cells: int) -> str:
    share, _, _, draws, _ = cell
    product = max(share, 1 / draws) * cells
    if not share:
        return f"méně než {czech(product * 100, 0)} % (víc počet rozdání nerozliší)"

    return f"{czech(product * 100, 0)} %" + (" (tedy nic)" if product >= 1 else "")


class Part:
    """
    One part of the family counted on its texts. measured() returns the statistic for every text and variant,
    the names of the best rules (only when asked) and whatever else the part keeps of the real wheel.
    """

    def __init__(self, texts: list[Text], frame: Frame) -> None:
        self.texts = texts
        self.frame = frame
        self.size = len(frame.signs)
        self.dealing = False
        self.kept: dict[int, tuple[np.ndarray, np.ndarray]] = {}
        self.firsts = [text.first for text in texts]
        self.groups = [np.lexsort((text.last, text.page)) for text in texts]
        self.keys = [(text.page * self.size + text.last)[group] for text, group in zip(texts, self.groups)]
        self.recount()

    def deal(self, dealer: np.random.Generator) -> None:
        """
        The first glyphs of every text dealt anew inside the page and the last glyph before them.
        """
        for text, first, group, key in zip(self.texts, self.firsts, self.groups, self.keys):
            again = np.empty_like(first)
            again[group] = first[group][np.lexsort((dealer.random(len(first)), key))]
            text.first = again
        self.recount()

    def restore(self) -> None:
        for text, first in zip(self.texts, self.firsts):
            text.first = first
        self.recount()

    def recount(self) -> None:
        """
        Counts the texts again. While self.dealing is set only the first glyphs have moved, inside the page
        and the last glyph before them, so whatever is expected of a page stays as it was.
        """
        raise NotImplementedError

    def measured(self, masks: np.ndarray, labels: Labels, naming: bool) -> tuple[np.ndarray, list[list[str]], np.ndarray | None]:
        raise NotImplementedError

    def same(self, found: Found, column: int, plan: Plan) -> bool:
        return False


class Fixed(Part):
    """
    One phi for the whole text. The statistic is the sum of the cut-off surpluses of the cells a rule gives;
    the z of the wide search is kept beside it.
    """

    def recount(self) -> None:
        tables = [page_tables(text, self.size) for text in self.texts]
        self.seen = np.array([table.sum(axis=0) for table in tables])
        self.expected = np.array([np.einsum("pi,po->io", table.sum(axis=2), table.sum(axis=1) / np.maximum(table.sum(axis=(1, 2)), 1)[:, None]) for table in tables])
        self.sizes = np.maximum(self.seen.sum(axis=2), 1)
        self.cut = np.clip((self.seen - self.expected) / np.sqrt(self.expected + 1), -CAP, CAP).reshape(len(self.texts), -1)
        self.gain = (self.seen - self.expected).reshape(len(self.texts), -1)

    def measured(self, masks: np.ndarray, labels: Labels, naming: bool) -> tuple[np.ndarray, list[list[str]], np.ndarray | None]:
        given = masks.reshape(-1, self.size, self.size).astype(np.float32)
        flat = np.ascontiguousarray(given.reshape(len(given), -1).T)
        capped = (self.cut @ flat).reshape(len(self.texts), len(VARIANTS), TURNS)
        z = (self.gain @ flat / np.sqrt(spread_of(self.expected, self.sizes, given) + 1)).reshape(capped.shape)
        names: list[list[str]] = []
        if naming:
            self.masks, self.capped, self.z = masks, capped, z
            names = [[rule_name(Plan(TEXT, variant, int(capped[text, variant].argmax()))) for variant in range(len(VARIANTS))] for text in range(len(self.texts))]

        return capped.max(axis=2), names, z.max(axis=2)

    def same(self, found: Found, column: int, plan: Plan) -> bool:
        return self.near(self.capped[column], plan)

    def same_by_z(self, column: int, plan: Plan) -> bool:
        return self.near(self.z[column], plan)

    def near(self, scores: np.ndarray, plan: Plan) -> bool:
        """
        Whether the best rule gives nearly the table of the planted one (shared cells over all cells of the
        two at least NEAR) and reads the same ring.
        """
        variant, turn = np.unravel_index(scores.argmax(), scores.shape)
        one, other = self.masks[variant, turn], self.masks[plan.variant, plan.turn]
        return VARIANTS[variant][0] == VARIANTS[plan.variant][0] and (one & other).sum() >= NEAR * (one | other).sum()


class ByPage(Part):
    """
    One phi for every page: for every page the surpluses of the cells of its seam table over what the seam of
    the whole text gives, cut off at +-CAP; the best turn's sum over the cells it gives, summed over the pages.
    """

    def recount(self) -> None:
        self.cut = []
        for text in self.texts:
            table = page_tables(text, self.size)
            share = table.sum(axis=0) / np.maximum(table.sum(axis=(0, 2)), 1)[:, None]
            expected = table.sum(axis=2, keepdims=True) * share[None]
            self.cut.append(np.clip((table - expected) / np.sqrt(expected + 1), -CAP, CAP).reshape(len(table), -1))

    def measured(self, masks: np.ndarray, labels: Labels, naming: bool) -> tuple[np.ndarray, list[list[str]], np.ndarray | None]:
        flat = np.ascontiguousarray(masks.reshape(-1, self.size * self.size).T).astype(np.float32)
        out = np.zeros((len(self.texts), len(VARIANTS)))
        for number, cut in enumerate(self.cut):
            out[number] = (cut @ flat).reshape(len(cut), len(VARIANTS), -1).max(axis=2).sum(axis=0)

        names = [[f"{PAGE}: {NAMES[read]} → {NAMES[told]}, {source}" for read, told, source in VARIANTS] for _ in self.texts] if naming else []
        return out, names, None


class ByLine(Part):
    """
    One phi for every line: the sum over the lines of the best turn's hits above what the seam of the page
    gives, over their spread. Turns every LINE_TURN degrees.
    """

    def recount(self) -> None:
        if self.dealing:
            self.cells = [sparse.csr_matrix((np.ones(len(line), np.float32), (line, text.last * self.size + text.first)), shape=cells.shape) for text, line, cells in zip(self.texts, self.lines, self.cells)]
            return

        self.own = np.random.default_rng(66)
        self.cells, self.places, self.pages, self.shares, self.lines = [], [], [], [], []
        for text in self.texts:
            line = np.unique(text.line, return_inverse=True)[1]
            lines = line.max() + 1
            ones = np.ones(len(line), np.float32)
            self.lines.append(line)
            self.cells.append(sparse.csr_matrix((ones, (line, text.last * self.size + text.first)), shape=(lines, self.size * self.size)))
            self.places.append(np.bincount(line * self.size + text.last, minlength=lines * self.size).reshape(lines, self.size).astype(np.float32))
            page = np.zeros(lines, np.int64)
            page[line] = text.page
            self.pages.append(page)
            table = page_tables(text, self.size)
            self.shares.append(table / np.maximum(table.sum(axis=2, keepdims=True), 1))

    def measured(self, masks: np.ndarray, labels: Labels, naming: bool) -> tuple[np.ndarray, list[list[str]], np.ndarray | None]:
        given = masks[:, :: LINE_TURN // TURN].reshape(-1, self.size, self.size).astype(np.float32)
        flat = np.ascontiguousarray(given.reshape(len(given), -1).T)
        if not self.dealing or not self.kept:
            for number, (places, page, share) in enumerate(zip(self.places, self.pages, self.shares)):
                chance = np.einsum("rio,pio->pri", given, share)[page]
                self.kept[number] = (np.einsum("li,lri->lr", places, chance), np.einsum("li,lri->lr", places, chance * (1 - chance)))

        out = self.summed(flat)
        if not self.dealing:
            self.dealing = True
            for _ in range(OWN_DEALS):
                self.deal(self.own)
                out -= self.summed(flat) / OWN_DEALS
            self.restore()
            self.dealing = False

        names = [[f"{LINE}: {NAMES[read]} → {NAMES[told]}, {source}" for read, told, source in VARIANTS] for _ in self.texts] if naming else []
        return out, names, None

    def summed(self, flat: np.ndarray) -> np.ndarray:
        """
        For every text and variant the sum over the lines of the surplus of the best turn.
        """
        out = np.zeros((len(self.texts), len(VARIANTS)))
        for number, cells in enumerate(self.cells):
            expected, spread = self.kept[number]
            surplus = (cells @ flat - expected) / np.sqrt(spread + 1)
            out[number] = surplus.reshape(len(expected), len(VARIANTS), -1).max(axis=2).sum(axis=0)

        return out


class Stepped(Part):
    """
    Phi carried as a state: after every word the telling ring is turned by a fixed number of its places.
    """

    def recount(self) -> None:
        if not self.dealing:
            self.held = {}
        for counter in COUNTERS:
            for size in set(self.frame.sizes.values()):
                if self.dealing:
                    seen = np.array([seen_in(text, getattr(text, counter) % size, size, self.size) for text in self.texts])
                    self.held[counter, size] = (seen,) + self.held[counter, size][1:]
                    continue

                kept = [held(text, getattr(text, counter) % size, size, self.size) for text in self.texts]
                self.held[counter, size] = tuple(np.array([one[place] for one in kept]) for place in range(3))

    def measured(self, masks: np.ndarray, labels: Labels, naming: bool) -> tuple[np.ndarray, list[list[str]], np.ndarray | None]:
        texts = len(self.texts)
        out = np.full((texts, len(VARIANTS)), -np.inf)
        names = [["" for _ in VARIANTS] for _ in self.texts]
        if naming:
            self.rules = [[(0, "", 0) for _ in VARIANTS] for _ in self.texts]
        for variant, (_, told, _) in enumerate(VARIANTS):
            size = self.frame.sizes[told]
            given = masks[variant].astype(np.float32)
            flat = np.ascontiguousarray(given.reshape(TURNS, -1).T)
            states = np.arange(size)[None, :]
            for counter in COUNTERS:
                seen, expected, _ = self.held[counter, size]
                gain = ((seen - expected).reshape(texts * size, -1) @ flat).reshape(texts, size, TURNS)
                spread = (expected.reshape(texts * size, -1) @ flat).reshape(texts, size, TURNS)
                for step in STEPS:
                    turns = (np.arange(TURNS)[:, None] + self.frame.offsets[step, size][None, :]) % TURNS
                    scores = gain[:, states, turns].sum(axis=2) / np.sqrt(spread[:, states, turns].sum(axis=2) + 1)
                    best = scores.max(axis=1)
                    for text in np.flatnonzero(best > out[:, variant]):
                        out[text, variant] = best[text]
                        if naming:
                            start = int(scores[text].argmax())
                            self.rules[text][variant] = (step, counter, start)
                            names[text][variant] = rule_name(Plan(STEP, variant, start, step=step, counter=counter))

        return out, names if naming else [], None

    def same(self, found: Found, column: int, plan: Plan) -> bool:
        variant = int(found.best[0, column].argmax())
        step, counter, _ = self.rules[column][variant]
        return VARIANTS[variant][:2] == VARIANTS[plan.variant][:2] and step == plan.step and counter == plan.counter


class ByState(Part):
    """
    Phi set by the first glyph of the line: that sign, found on the ring that is read (its angle added to the
    pointer) or on the ring that tells (its angle taken off the pointer), sets the turn.
    """

    def recount(self) -> None:
        if self.dealing:
            self.seen = np.array([seen_in(text, text.state, self.size, self.size) for text in self.texts])
            return

        kept = [held(text, text.state, self.size, self.size) for text in self.texts]
        self.seen, self.expected, self.sizes = (np.array([one[place] for one in kept]) for place in range(3))

    def measured(self, masks: np.ndarray, labels: Labels, naming: bool) -> tuple[np.ndarray, list[list[str]], np.ndarray | None]:
        texts, size = len(self.texts), self.size
        out = np.full((texts, len(VARIANTS)), -np.inf)
        names = [["" for _ in VARIANTS] for _ in self.texts]
        if naming:
            self.rules = [[(False, 0) for _ in VARIANTS] for _ in self.texts]
        gain_of = (self.seen - self.expected).reshape(texts, -1)
        expected = self.expected.reshape(texts, -1)
        for variant, (read, told, _) in enumerate(VARIANTS):
            for on_told in (False, True):
                marks = labels.read[told if on_told else read]
                angles = self.frame.angles[variant][int(on_told)]
                wide = np.zeros((TURNS, size, size, size), bool)
                for slot in np.flatnonzero(marks >= 0):
                    wide[:, marks[slot]] |= np.roll(masks[variant], angles[slot] if on_told else -angles[slot], axis=0)

                given = np.ascontiguousarray(wide.reshape(TURNS, -1).T).astype(np.float32)
                scores = gain_of @ given / np.sqrt(expected @ given + 1)
                best = scores.max(axis=1)
                for text in np.flatnonzero(best > out[:, variant]):
                    out[text, variant] = best[text]
                    if naming:
                        pointer = int(scores[text].argmax())
                        self.rules[text][variant] = (on_told, pointer)
                        names[text][variant] = rule_name(Plan(STATE, variant, pointer, on_told=on_told))

        return out, names if naming else [], None

    def same(self, found: Found, column: int, plan: Plan) -> bool:
        variant = int(found.best[0, column].argmax())
        on_told, pointer = self.rules[column][variant]
        apart = abs((pointer - plan.turn + TURNS // 2) % TURNS - TURNS // 2)
        return VARIANTS[variant][:2] == VARIANTS[plan.variant][:2] and on_told == plan.on_told and apart * TURN <= 8


@dataclass
class Wheel:
    row: list[Word]
    fourth: list[Word]


@dataclass
class Frame:
    signs: tuple[str, ...]
    index: dict[str, int]
    tables: list[np.ndarray]
    angles: list[tuple[np.ndarray, np.ndarray]]
    sizes: dict[str, int]
    offsets: dict[tuple[int, int], np.ndarray]


@dataclass
class Labels:
    read: dict[str, np.ndarray]
    told: dict[str, np.ndarray]


@dataclass(eq=False)
class Text:
    name: str
    page: np.ndarray
    line: np.ndarray
    at: np.ndarray
    run: np.ndarray
    state: np.ndarray
    last: np.ndarray
    first: np.ndarray


@dataclass
class Plan:
    part: str
    variant: int
    turn: int
    step: int = 0
    counter: str = "at"
    on_told: bool = False
    fresh: bool = False
    whole: bool = False
    drawn: np.ndarray | None = None


@dataclass
class Control:
    text: Text
    plan: Plan
    share: float
    swapped: float
    kept: float
    usable: float


@dataclass
class Found:
    part: Part
    best: np.ndarray
    named: list[list[str]]
    other: np.ndarray | None


if __name__ == "__main__":
    main()
