"""
Is the seam a turn of the rings of the wheel of f57v against one another? (RemoteFox, 8 Oct 2026: "find the
letters on the wheel and watch what happens when you rotate it so that different things line up, say the
current sign and the last one of the word before, because we know from the statistics that they are tied")

Older tests of the same thought used an abstract table (I36) or a ring in whatever order fits best (I43).
New here: the signs are taken in the order and at the angles in which they really stand on the rings, and a
rule is a way of reading one sign off the wheel from other signs.

Rules     One input (9 relations of the text, 2 224 rules each):
            step     the output stands a fixed number of places after the input on one ring (the row of
                     seventeen, ring 4, the items of ring 1, of ring 3);
            turned   the input is found on one ring and the output is what stands against it on another ring
                     turned by a fixed angle (every TURN degrees; "as drawn" is the turn of 0 degrees).
          A state and an input (3 relations, 824 rules each): the state sets the turn and the input is read
          through it, by places (output place = place of the input +- place of the state + k, on the row and
          on ring 4) and by angles (the row and ring 4 as two discs, the state against a pointer).
          A kept alignment (1 relation, 106 rules): the last glyph of the word before is set against the first
          glyph of the word; the first glyph of the next word is what then stands against the last glyph of
          the word (RemoteFox's own wording), by places and by angles.
          A sign of a ring that is repeated gives several outputs; a rule hits when the true output is one of
          them. Inputs are the single signs of the rings; an output read off a word of a ring is that word's
          first glyph, last glyph, start or ending.
Measure   For a rule and a text: hits minus the hits expected when the outputs are dealt anew inside the page
          (for the rules with a state: inside the page and the input that is read, so the seam itself is
          held), over the spread of that, sqrt(spread + 1). For a relation, a part of the family and a text:
          the best rule.
Null      The wheel with its signs dealt anew among their places (the row: its seventeen places, the same in
          all four quarters; rings 1, 3 and 4: their items), SCRAMBLES times, the same search on each. The
          share of scrambled wheels whose best rule is at least as good is the answer, and it already pays
          for the number of rules. This null holds everything the text does (the seam, the tall glyph after
          -y, the page), because the text is not touched; it asks only whether the real order of the signs
          matters. The three strongest findings are counted again with the outputs dealt anew in the text.
          With --within (added after the first full run, which showed the best rule of the rarest row to be
          a different one in every hand) the signs are dealt only among the places of signs of their kind:
          letters the text writes (at least USED times at the edge of a word) among the places of such
          letters, words among the places of words, the other signs left where they are. The first null
          also moves the letters of the text apart, and the real row has them crowded at its start; rules
          that add and subtract places then have more to work with on the real row, whatever its order.
Planted   Text of one hand with a rule of the family written into it: at a share of the places where the
          rule can be used the word is swapped for a word of the same page that starts as the rule says, the
          rest of the text (with its real seam) left as it is. Four rules (a step on the row, a turn of
          ring 4 under the row, the line's first glyph as the state, the kept alignment), shares SHARES; and
          the same text with the words of a page in a random order. The search must find the rule, name its
          parameter, and find nothing in the shuffled text. The two parts of the family that are followed
          up with FOLLOWED wheels are counted on SHUFFLED shuffled texts as well: there the shares must
          come out even, or the family favours the real wheel whatever the text says.
Leaf      f66r and f49v with the sign of the column before the line as the input or as the state (null also:
          the signs dealt anew among the lines), and the column of words of f66r laid on ring 4 as I70 found
          it: is there one turn of the row that puts the signs of the column against the items of their
          words, does a pointer then show how the line starts, and RemoteFox's "set the wheel so that y and
          o are aligned".
Text      Hands 1, 2, 3 together and one by one, and hand 5 (the leaf f66r), six forms of the corpus
          (metrics.STACKS). First lines of paragraphs left out; only words inside a line. f and p count as
          one sign (the ninth place of the row); nothing else is merged (t and k stand on different places).
Predicted (before the first run) Nothing: the real order of the rings will not catch the seam better than a
          scrambled one, in no relation and no form of the text; the planted rules will be found from a
          fifth of the places up and named rightly.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/wheel_rotation_search.py > wheel_rotation_search_run.txt
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/wheel_rotation_search.py --within > wheel_rotation_search_within_run.txt
"""

from __future__ import annotations

import sys
import time
import corpus
import random
import metrics
import argparse
import functools
import column_f49v
import numpy as np
import f66r_figure as leaf
import f57v_turntable as wheel
from scipy import sparse
from word_parts import split
from word_parts import ENDINGS
from word_parts import PREFIXES
from f57v_reading import joined
from dataclasses import replace
from dataclasses import dataclass
from f66r_wheel_match import czech
from f66r_wheel_match import glyphs
from f66r_wheel_match import tokens

SCRAMBLES = 200
DEALS = 300
RECOUNTS = 2000
FOLLOWED = 2000
USED = 20
SHUFFLED = 12
TURN = 2
HANDS = ("123", "1", "2", "3", "5")
SHARES = (0.05, 0.1, 0.2, 0.35, 0.5)
PLANTED_HAND = "3"
PLANTED_STACK = "written"
PLANTED_STEP = 5
PLANTED_TURN = 40
PLANTED_STATE = 4
I70_START = 16
RARE = 0.05
SHOWN = 6
OTHER = "·"
ROW = "řada"
DISCS = ("prstenec2", "prstenec4", "prstenec1", "prstenec3")
NAMES = {ROW: "řada", "prstenec2": "řada", "prstenec4": "4. prstenec", "prstenec1": "1. prstenec", "prstenec3": "3. prstenec"}
STEPPED = "krok po prstenci"
DRAWN = "dva prstence, jak jsou nakreslené"
TURNED = "dva prstence, jeden pootočený"
BY_PLACES = "po místech"
BY_ANGLES = "po úhlech"
STACK_NAMES = {"written": "jak je psán", "clean": "očištěný", "careful": "opatrný řez", "loose": "volný řez", "standing": "samostatná slova", "bucket": "bucket"}

Word = tuple[str, ...]
Pages = list[list[list[Word]]]

within_kinds = False
letters_of_text: frozenset[str] = frozenset()


def main() -> None:
    options = argparse.ArgumentParser()
    options.add_argument("--scrambles", type=int, default=SCRAMBLES)
    options.add_argument("--deals", type=int, default=DEALS)
    options.add_argument("--within", action="store_true", help="deal the signs of a ring only among the places of signs of their kind")
    chosen = options.parse_args()
    global within_kinds, letters_of_text
    within_kinds = chosen.within
    dealer = np.random.default_rng(8)
    rng = random.Random(8)

    rings = read_wheel()
    alphabets = alphabets_of(rings)
    blocks = geometry(rings)
    show_wheel(rings, blocks)
    signs_facing_signs(rings, dealer)

    written = {(hands, stack): pages for hands in HANDS for stack, pages in manuscript(hands).items()}
    texts = [Text(f"{hands}|{stack}", "rukopis", places_of(pages, alphabets)) for (hands, stack), pages in written.items()]
    letters_of_text = written_letters(texts[0], alphabets)
    show_reach(texts, rings, alphabets)
    controls = planted_texts(written[PLANTED_HAND, PLANTED_STACK], rings, alphabets, rng)
    leaves = leaf_texts(alphabets)
    texts += list({id(control.text): control.text for control in controls}.values()) + [text for text, _, _ in leaves]

    counts = [counted(relation, texts, alphabets) for relation in RELATIONS]
    search = searched(rings, blocks, alphabets, counts, len(texts), chosen.scrambles, dealer)
    note(f"search done in {time.time() - search.started:.0f} s")

    show_controls(controls, texts, search, blocks)
    rows = show_manuscript(texts, search, blocks, chosen.scrambles)
    show_strongest(rows, texts, search, blocks, counts, alphabets, dealer)
    print("## Doměření s více koly\n")
    print(f"Jen jedna část rodiny a jeden vztah, {FOLLOWED} kol se znaky rozdanými znovu: nejvzácnější řádek tabulky (vybraný po prohlédnutí, násobit {len(rows)}) a krok po prstenci pro šev (řečený předem jako nejjednodušší pravidlo).\n")
    shuffled = [Text("", "", places_of(shuffled_pages(written[PLANTED_HAND, PLANTED_STACK], rng), alphabets)) for _ in range(SHUFFLED)]
    for number, name in dict.fromkeys(((rows[0][2], rows[0][3]), (0, STEPPED))):
        followed(number, name, rings, blocks, alphabets, counts[number], texts, shuffled, dealer)
    show_leaves(leaves, texts, search, blocks, alphabets, chosen.deals, dealer)
    column_words_on_ring(rings, alphabets, dealer)


def read_wheel() -> dict[str, Ring]:
    """
    The four rings as RemoteFox reads them, every sign and word with the angle of its middle and the start of
    its cell (half the gap to the neighbour before it), and the row of seventeen once more by places only.
    """
    items = joined(wheel.ring_items())
    rings = {name: ring_of(name, items[name]) for name in DISCS}
    rings[ROW] = Ring(ROW, rings["prstenec2"].tokens[:17], np.zeros(0), np.zeros(0))
    return rings


def ring_of(name: str, items: list[tuple[str, float, float]]) -> Ring:
    slots = []
    for item in items:
        pieces = tokens(name, [item])
        if name == "prstenec2":
            pieces = pieces[:1]
        width = (item[2] - item[1]) % 360
        slots += [(piece, item[1] + width * place / len(pieces), item[1] + width * (place + 1) / len(pieces)) for place, piece in enumerate(pieces)]

    starts = np.array([start for _, start, _ in slots])
    ends = np.array([end for _, _, end in slots])
    gaps = (starts - np.roll(ends, 1)) % 360
    return Ring(name, [same_word(piece) for piece, _, _ in slots], (starts + ((ends - starts) % 360) / 2) % 360, (starts - gaps / 2) % 360)


def same_word(word: Word) -> Word:
    return tuple(same(glyph) for glyph in word)


def same(glyph: str) -> str:
    return "p" if glyph == "f" else glyph


def alphabets_of(rings: dict[str, Ring]) -> dict[str, tuple[str, ...]]:
    """
    The signs a rule can read: the single signs of the wheel that are letters; and the starts and the endings
    of word_parts. The last place of every alphabet is everything else, which no rule gives.
    """
    signs = tuple(sorted({token[0] for ring in rings.values() for token in ring.tokens if len(token) == 1 and not token[0].isdigit()})) + (OTHER,)
    return {"first": signs, "last": signs, "prefix": tuple("".join(part) for part in PREFIXES) + (OTHER,), "ending": tuple(sorted({"".join(part) for part in ENDINGS})) + (OTHER,)}


def geometry(rings: dict[str, Ring]) -> list[Block]:
    """
    Every rule as a table: for the places of its inputs on their rings the place of the output on its ring.
    The tables do not depend on which sign stands where, so a scrambled wheel reuses them.
    """
    row, fourth = len(rings[ROW].tokens), len(rings["prstenec4"].tokens)
    blocks = [stepped(ROW, row, range(row)), stepped("prstenec4", fourth, range(fourth))]
    blocks += [stepped(name, len(rings[name].tokens), (-3, -2, -1, 1, 2, 3)) for name in ("prstenec1", "prstenec3")]
    blocks += [turned(rings, read, told) for read in DISCS for told in DISCS if read != told]
    blocks += [state_by_places(ROW, row), state_by_places("prstenec4", fourth)]
    blocks += [state_by_angles(rings, on_fixed, fixed, "prstenec2" if fixed == "prstenec4" else "prstenec4") for fixed in ("prstenec2", "prstenec4") for on_fixed in (True, False)]
    blocks += [kept_by_places(ROW, row), kept_by_places("prstenec4", fourth)]
    blocks += [kept_by_angles(rings, "prstenec2", "prstenec4"), kept_by_angles(rings, "prstenec4", "prstenec2")]
    return blocks


def stepped(name: str, size: int, steps: range | tuple[int, ...]) -> Block:
    table = (np.arange(size)[None, :] + np.array(steps)[:, None]) % size
    return Block("two", (name,), name, table, [step_rule(name, step) for step in steps], {STEPPED: list(range(len(steps)))})


def step_rule(name: str, step: int) -> str:
    return f"{NAMES[name]}, krok {step:+d}"


def turned(rings: dict[str, Ring], read: str, told: str) -> Block:
    turns = np.arange(0, 360, TURN)
    table = cell_of(rings[told], rings[read].middles[None, :] - turns[:, None])
    return Block("two", (read,), told, table, [turn_rule(read, told, turn) for turn in turns], {TURNED: list(range(len(turns))), DRAWN: [0]})


def turn_rule(read: str, told: str, turn: int) -> str:
    return f"vstup {NAMES[read]}, výstup {NAMES[told]} pootočený o {turn}°"


def cell_of(ring: Ring, angles: np.ndarray) -> np.ndarray:
    """
    The place of the ring in whose cell every angle lies.
    """
    offsets = (ring.edges - ring.edges[0]) % 360
    return np.searchsorted(offsets, (angles - ring.edges[0]) % 360, side="right") - 1


def state_by_places(name: str, size: int) -> Block:
    places = np.arange(size)
    tables, rules = [], []
    for sign in (1, -1):
        for shift in range(size):
            tables.append((places[None, :] + sign * places[:, None] + shift) % size)
            rules.append(state_rule(name, sign, shift))

    return Block("state", (name, name), name, np.array(tables), rules, {BY_PLACES: list(range(len(rules)))})


def state_rule(name: str, sign: int, shift: int) -> str:
    return f"{NAMES[name]}: místo výstupu = místo čteného znaku {'+' if sign > 0 else '−'} místo stavu + {shift}"


def state_by_angles(rings: dict[str, Ring], on_fixed: bool, fixed: str, moved: str) -> Block:
    """
    Two discs. The read sign is found on the fixed disc and the output is what stands against it on the moved
    one. The state sets the turn: either it is found on the fixed disc and the pointer of the moved disc is
    put against it, or it is found on the moved disc and put against the pointer of the fixed one.
    """
    pointers = np.arange(0, 360, TURN)[:, None, None]
    read = rings[fixed].middles[None, None, :]
    if on_fixed:
        table = cell_of(rings[moved], read - rings[fixed].middles[None, :, None] + pointers)
    else:
        table = cell_of(rings[moved], read + rings[moved].middles[None, :, None] - pointers)

    rules = [f"stav na: {NAMES[fixed if on_fixed else moved]}, čtený znak na: {NAMES[fixed]}, výstup na: {NAMES[moved]}, ukazatel na {pointer}°" for pointer in pointers.ravel()]
    return Block("state", (fixed if on_fixed else moved, fixed), moved, table, rules, {BY_ANGLES: list(range(len(rules)))})


def kept_by_places(name: str, size: int) -> Block:
    places = np.arange(size)
    first, second, read = places[:, None, None], places[None, :, None], places[None, None, :]
    tables, rules = [], []
    for sign in (1, -1):
        for shift in range(size):
            tables.append((read + sign * (second - first) + shift) % size)
            rules.append(kept_rule(name, sign, shift))

    return Block("kept", (name, name, name), name, np.array(tables), rules, {BY_PLACES: list(range(len(rules)))})


def kept_rule(name: str, sign: int, shift: int) -> str:
    return f"{NAMES[name]}: místo výstupu = místo konce slova {'+' if sign > 0 else '−'} (místo jeho začátku − místo konce slova před ním) + {shift}"


def kept_by_angles(rings: dict[str, Ring], fixed: str, moved: str) -> Block:
    first, second, read = rings[fixed].middles[:, None, None], rings[moved].middles[None, :, None], rings[fixed].middles[None, None, :]
    table = cell_of(rings[moved], second + read - first)[None]
    rule = f"konec slova před ním na: {NAMES[fixed]}, začátek slova proti němu na: {NAMES[moved]}; výstup na: {NAMES[moved]} proti konci slova na: {NAMES[fixed]}"
    return Block("kept", (fixed, moved, fixed), moved, table, [rule], {BY_ANGLES: [0]})


def show_wheel(rings: dict[str, Ring], blocks: list[Block]) -> None:
    print("# Je šev pootočení prstenců kola proti sobě?\n")
    print("## Kolo, jak ho hledání čte\n")
    for name in (ROW, "prstenec4", "prstenec1", "prstenec3"):
        print(f"- **{NAMES[name]}** ({len(rings[name].tokens)} míst): " + " ".join(f"`{''.join(token)}`" for token in rings[name].tokens))
    print("\n`f` a `p` jsou jeden znak (`p`); `169` s `v` vedle sebe je jedno místo řady.\n")
    print("## Kolik pravidel\n")
    print("| rodina | část | pravidel na jeden vztah | vztahů |")
    print("|---|---|---|---|")
    for family, label in FAMILIES.items():
        for part, members in parts_of(blocks, family).items():
            print(f"| {label} | {part} | {len(members)} | {sum(1 for relation in RELATIONS if relation.family == family)} |")
    total = sum(len(rules_of(blocks, relation.family)) for relation in RELATIONS)
    print(f"\nPravidel krát vztahů: {total}. Část „{DRAWN}“ je podmnožina části „{TURNED}“ (pootočení o 0°).\n")


def signs_facing_signs(rings: dict[str, Ring], dealer: np.random.Generator) -> None:
    """
    The wheel by itself, no text: how many single signs of one ring stand against the same sign of another
    ring, as drawn and at the best turn. Null: the items of the first ring dealt anew among their places.
    """
    print("## Kolo samo: stojí znak proti témuž znaku jiného prstence?\n")
    print(f"Jednotlivé znaky jednoho prstence, které mají proti svému středu týž znak druhého prstence: jak jsou nakreslené, a při nejlepším pootočení (360 pootočení po stupni). Nula: položky prvního prstence rozdané znovu mezi svá místa ({RECOUNTS}krát).\n")
    print("| znaky prstence | proti znakům prstence | jednotlivých znaků | stejný znak proti sobě, jak je nakresleno | rozdané znovu | stejně nebo víc | nejlepší pootočení | stejných | rozdané znovu (nejlepší pootočení) | stejně nebo víc |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    turns = np.arange(360)
    for inner, outer in (("prstenec4", "prstenec2"), ("prstenec3", "prstenec2"), ("prstenec1", "prstenec2"), ("prstenec4", "prstenec3"), ("prstenec4", "prstenec1"), ("prstenec3", "prstenec1")):
        own = np.array([token[0] if len(token) == 1 else "" for token in rings[inner].tokens])
        other = np.array([token[0] if len(token) == 1 else "-" for token in rings[outer].tokens])
        against = other[cell_of(rings[outer], rings[inner].middles[None, :] - turns[:, None])]
        real = (against == own[None, :]).sum(axis=1)
        dealt = np.array([(against == dealer.permutation(own)[None, :]).sum(axis=1) for _ in range(RECOUNTS)])
        print(f"| {NAMES[inner]} | {NAMES[outer]} | {(own != '').sum()} | {real[0]} | {czech(dealt[:, 0].mean(), 1)} | {czech(np.mean(dealt[:, 0] >= real[0]) * 100, 1)} % | {turns[real.argmax()]}° | {real.max()} | {czech(dealt.max(axis=1).mean(), 1)} | {czech(np.mean(dealt.max(axis=1) >= real.max()) * 100, 1)} % |")

    inner, outer = rings["prstenec4"], rings["prstenec2"]
    cells = cell_of(outer, inner.middles)
    print("\nČtvrtý prstenec pod řadou, jak je nakresleno (položka čtvrtého prstence: znak řady nad jejím středem): " + ", ".join(f"`{''.join(token)}`: `{outer.tokens[cell][0]}`" for token, cell in zip(inner.tokens, cells)) + ".\n")


def parts_of(blocks: list[Block], family: str) -> dict[str, np.ndarray]:
    found: dict[str, list[int]] = {}
    first = 0
    for block in blocks:
        if block.family == family:
            for part, members in block.parts.items():
                found.setdefault(part, []).extend(first + member for member in members)
            first += len(block.rules)

    return {part: np.array(members) for part, members in found.items()}


def rules_of(blocks: list[Block], family: str) -> list[str]:
    return [rule for block in blocks if block.family == family for rule in block.rules]


def manuscript(hands: str) -> dict[str, Pages]:
    """
    The text of the hands in every form of the corpus, as pages of lines of words; the first line of every
    paragraph left out.
    """
    paragraphs = corpus.paragraph_tokens(hands=hands)
    out = {}
    for stack, layers in metrics.STACKS.items():
        pages: dict[str, list[list[Word]]] = {}
        for paragraph in paragraphs:
            for line in paragraph[1:]:
                words = [same_word(word) for token in line for word in corpus.words_of(token, layers)]
                if words:
                    pages.setdefault(line[0].page, []).append(words)
        out[stack] = list(pages.values())

    return out


def places_of(pages: Pages, alphabets: dict[str, tuple[str, ...]], states: list[list[str]] | None = None) -> Places:
    """
    Every word that has a word before it in its line, with what the relations ask about it. states gives the
    sign standing before every line (the leaves with a column); without it the state of a line is its first
    glyph.
    """
    index = {kind: {sign: place for place, sign in enumerate(signs)} for kind, signs in alphabets.items()}
    rows: dict[str, list[int]] = {name: [] for name in COLUMNS}
    page_of = []
    for number, page in enumerate(pages):
        for place, line in enumerate(page):
            state = states[number][place] if states else line[0][0]
            for at in range(1, len(line)):
                page_of.append(number)
                rows["line"].append(place_of(index["first"], state))
                rows["last_prev"].append(place_of(index["first"], line[at - 1][-1]))
                rows["first_prev"].append(place_of(index["first"], line[at - 1][0]))
                rows["last_before"].append(place_of(index["first"], line[at - 2][-1]) if at > 1 else -1)
                rows["own_first"].append(place_of(index["first"], line[at][0]) if len(line[at]) > 1 else -1)
                for kind in alphabets:
                    rows[kind].append(place_of(index[kind], said(line[at], kind)))

    return Places(np.array(page_of, dtype=np.int64), {name: np.array(values, dtype=np.int64) for name, values in rows.items()})


def place_of(index: dict[str, int], sign: str) -> int:
    return index.get(sign, len(index) - 1)


def said(word: Word, kind: str) -> str:
    if kind == "first":
        return word[0]

    if kind == "last":
        return word[-1]

    return cut(word)[kind == "ending"]


@functools.lru_cache(maxsize=None)
def cut(word: Word) -> tuple[str, str]:
    prefix, _, ending = split(word)
    return "".join(prefix), "".join(ending)


def show_reach(texts: list[Text], rings: dict[str, Ring], alphabets: dict[str, tuple[str, ...]]) -> None:
    """
    At how many places of the text a rule can be used at all: the share of the seams whose last glyph, first
    glyph, or both stand on the row (and on the row or ring 4 as a single sign).
    """
    signs = alphabets["first"]
    row = np.array([sign in {token[0] for token in rings[ROW].tokens} for sign in signs])
    wider = row | np.array([sign in {token[0] for token in rings["prstenec4"].tokens if len(token) == 1} for sign in signs])
    print("## Na kolika místech textu se pravidlo dá uplatnit\n")
    print("Švy uvnitř řádku (bez prvních řádků odstavců). Podíl švů, kde stojí v řadě sedmnácti poslední znak slova, první znak dalšího slova, a oba; v závorce totéž pro řadu a čtvrtý prstenec dohromady.\n")
    print("| ruce | podoba textu | švů | poslední znak | první znak | oba |")
    print("|---|---|---|---|---|---|")
    for text in texts:
        hands, stack = text.name.split("|")
        last, first = text.places.columns["last_prev"], text.places.columns["first"]
        shares = [f"{czech(100 * np.mean(one), 0)} % ({czech(100 * np.mean(other), 0)} %)" for one, other in ((row[last], wider[last]), (row[first], wider[first]), (row[last] & row[first], wider[last] & wider[first]))]
        print(f"| {hands} | {STACK_NAMES[stack]} | {len(last)} | " + " | ".join(shares) + " |")
    print()


def planted_texts(pages: Pages, rings: dict[str, Ring], alphabets: dict[str, tuple[str, ...]], rng: random.Random) -> list[Control]:
    """
    The text with each of four rules written into a share of the places where it can be used, and the same
    text with the words of every page in a random order.
    """
    row = [token[0] for token in rings[ROW].tokens]
    where = {sign: [place for place, other in enumerate(row) if other == sign] for sign in row}
    disc, fourth = rings["prstenec2"], rings["prstenec4"]

    def by_step(before: list[Word]) -> list[str]:
        return [row[(place + PLANTED_STEP) % len(row)] for place in where.get(before[-1][-1], [])]

    def by_turn(before: list[Word]) -> list[str]:
        slots = [slot for slot, token in enumerate(disc.tokens) if token == (before[-1][-1],)]
        return [fourth.tokens[cell][0] for cell in cell_of(fourth, disc.middles[slots] - PLANTED_TURN)]

    def by_state(before: list[Word]) -> list[str]:
        return [row[(read + state + PLANTED_STATE) % len(row)] for read in where.get(before[-1][-1], []) for state in where.get(before[0][0], [])]

    def by_kept(before: list[Word]) -> list[str]:
        if len(before) < 2:
            return []

        return [row[(read + second - first) % len(row)] for read in where.get(before[-1][-1], []) for second in where.get(before[-1][0], []) for first in where.get(before[-2][-1], [])]

    rules = (
        (by_step, 0, STEPPED, step_rule(ROW, PLANTED_STEP)),
        (by_turn, 0, TURNED, turn_rule("prstenec2", "prstenec4", PLANTED_TURN)),
        (by_state, 9, BY_PLACES, state_rule(ROW, 1, PLANTED_STATE)),
        (by_kept, 12, BY_PLACES, kept_rule(ROW, 1, 0)),
    )
    controls = []
    for wanted, relation, part, rule in rules:
        for share in SHARES:
            made, swapped, usable, places = planted(pages, wanted, share, rng)
            controls.append(Control(Text(f"zasazeno: {rule} ({czech(share * 100, 0)} %)", "kontrola", places_of(made, alphabets)), relation, part, rule, share, swapped / places, usable / places))

    shuffled = Text("zamíchaný text", "kontrola", places_of(shuffled_pages(pages, rng), alphabets))
    return controls + [Control(shuffled, relation, part, "", 0.0, 0.0, 0.0) for _, relation, part, _ in rules]


def shuffled_pages(pages: Pages, rng: random.Random) -> Pages:
    """
    The text with the words of every page in a random order, the lines as long as they were.
    """
    mixed = []
    for page in pages:
        words = [word for line in page for word in line]
        rng.shuffle(words)
        mixed.append([[words.pop() for _ in line] for line in page])

    return mixed


def planted(pages: Pages, wanted, share: float, rng: random.Random) -> tuple[Pages, int, int, int]:
    """
    Returns the text, the number of words swapped, the number of places where the rule could be used and the
    number of all places.
    """
    out, swapped, usable, places = [], 0, 0, 0
    for page in pages:
        starting: dict[str, list[Word]] = {}
        for line in page:
            for word in line:
                starting.setdefault(word[0], []).append(word)

        made = []
        for line in page:
            new = [line[0]]
            for word in line[1:]:
                options = [sign for sign in wanted(new) if sign in starting]
                places += 1
                usable += bool(options)
                if options and rng.random() < share:
                    word = rng.choice(starting[rng.choice(options)])
                    swapped += 1
                new.append(word)
            made.append(new)
        out.append(made)

    return out, swapped, usable, places


def leaf_texts(alphabets: dict[str, tuple[str, ...]]) -> list[tuple[Text, Pages, list[str]]]:
    """
    f66r and f49v with the sign of the column as the state of the line: the words inside the line, and the
    first word of the line alone (as a line of the sign and that word, so the sign is its only neighbour).
    """
    out = []
    for name, lines, signs in (("f66r", *f66r_lines()), ("f49v", *f49v_lines())):
        firsts = [[(sign,), line[0]] for sign, line in zip(signs, lines)]
        out.append((Text(f"{name}: znak sloupce a slova řádku", "list", places_of([lines], alphabets, [signs])), lines, signs))
        out.append((Text(f"{name}: znak sloupce a první slovo řádku", "list", places_of([firsts], alphabets, [signs])), firsts, signs))

    return out


def f66r_lines() -> tuple[list[list[Word]], list[str]]:
    """
    The lines of f66r that have a sign of the column at their height, and those signs.
    """
    rows = leaf.read_rows()
    lines = [[same_word(glyphs(word)) for word in words] for _, words in leaf.read_lines()]
    found = [(same(shown_sign(rows["znak"][sign].text)), lines[line]) for sign, line in sign_lines(rows) if line is not None]
    return [line for _, line in found], [sign for sign, _ in found]


def shown_sign(text: str) -> str:
    return text.replace("@", "").replace(";", "")


def sign_lines(rows: dict[str, list[leaf.Row]]) -> list[tuple[int, int | None]]:
    """
    For every sign of the column of f66r the line at its height, or None: the pairing of signs and lines in
    their order with the least sum of distances, a sign or a line left alone costing leaf.ALONE points (the
    pairing of f66r_figure.transcript).
    """
    signs, lines = rows["znak"], rows["radek"]
    cost = np.zeros((len(signs) + 1, len(lines) + 1))
    cost[:, 0] = np.arange(len(signs) + 1) * leaf.ALONE
    cost[0, :] = np.arange(len(lines) + 1) * leaf.ALONE
    for sign in range(1, len(signs) + 1):
        for line in range(1, len(lines) + 1):
            cost[sign, line] = min(cost[sign - 1, line] + leaf.ALONE, cost[sign, line - 1] + leaf.ALONE, cost[sign - 1, line - 1] + abs(signs[sign - 1].middle - lines[line - 1].middle))

    paired, sign, line = [], len(signs), len(lines)
    while sign:
        if line and cost[sign, line] == cost[sign - 1, line - 1] + abs(signs[sign - 1].middle - lines[line - 1].middle):
            sign, line = sign - 1, line - 1
            paired.append((sign, line))
        elif cost[sign, line] == cost[sign - 1, line] + leaf.ALONE:
            sign -= 1
            paired.append((sign, None))
        else:
            line -= 1

    return paired[::-1]


def f49v_lines() -> tuple[list[list[Word]], list[str]]:
    column, lines = column_f49v.read()
    return [[same_word(word) for word in line] for line in lines], [same(sign) for sign in column]


def counted(relation: Relation, texts: list[Text], alphabets: dict[str, tuple[str, ...]]) -> Counts:
    """
    For every text how often every output was seen after every combination of inputs, and how often it would
    be with the outputs dealt anew inside the page (and inside the read input, when there is a state).
    """
    size, told = len(alphabets["first"]), len(alphabets[relation.kind])
    contexts = size ** len(relation.inputs)
    seen = np.zeros((contexts * told, len(texts)), np.float32)
    expected = np.zeros((contexts * told, len(texts)), np.float32)
    for column, text in enumerate(texts):
        context, output, stratum = laid(relation, text.places, size)
        if not len(context):
            continue

        ones = np.ones(len(context), np.float32)
        by_context = sparse.csr_matrix((ones, (stratum, context)), shape=(stratum.max() + 1, contexts))
        by_output = sparse.csr_matrix((ones, (stratum, output)), shape=(stratum.max() + 1, told))
        weights = sparse.diags(1 / np.asarray(by_context.sum(axis=1)).ravel())
        seen[:, column] = sparse.csr_matrix((ones, (context, output)), shape=(contexts, told)).toarray().ravel()
        expected[:, column] = (by_context.T @ weights @ by_output).toarray().ravel()

    return Counts(seen, expected, np.maximum(seen.reshape(contexts, told, -1).sum(axis=1), 1))


def laid(relation: Relation, places: Places, size: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    The places where the relation can be asked: the combination of inputs, the output, and the group inside
    which the null deals the outputs anew.
    """
    inputs = [places.columns[name] for name in relation.inputs]
    output = places.columns[relation.output]
    kept = np.all([column >= 0 for column in inputs], axis=0) if len(output) else np.zeros(0, bool)
    if not kept.any():
        return np.zeros(0, np.int64), np.zeros(0, np.int64), np.zeros(0, np.int64)

    context = np.ravel_multi_index([column[kept] for column in inputs], (size,) * len(inputs))
    held = inputs[-1][kept] if len(inputs) > 1 else 0
    stratum = np.unique(places.page[kept] * size + held, return_inverse=True)[1]
    return context, output[kept], stratum


def searched(rings: dict[str, Ring], blocks: list[Block], alphabets: dict[str, tuple[str, ...]], counts: list[Counts], texts: int, scrambles: int, dealer: np.random.Generator) -> Search:
    """
    The best rule of every part of the family for every relation and text, on the real wheel and on the
    scrambled ones.
    """
    parts = {family: parts_of(blocks, family) for family in FAMILIES}
    best = [np.zeros((scrambles + 1, len(parts[relation.family]), texts)) for relation in RELATIONS]
    search = Search(time.time(), best, [], {}, parts)
    for turn in range(scrambles + 1):
        now = rings if turn == 0 else scrambled(rings, dealer)
        labels = labelled(now, alphabets)
        made: dict[tuple[str, str], np.ndarray] = {}
        spread_out: dict[tuple[str, str], Cells] = {}
        for number, relation in enumerate(RELATIONS):
            key = (relation.family, relation.kind)
            if key not in made:
                made[key] = masks(blocks, labels, relation.family, len(alphabets["first"]), len(alphabets[relation.kind]), relation.kind)
                spread_out[key] = cells_of(made[key])
            scores = scored(spread_out[key], counts[number])
            for place, members in enumerate(parts[relation.family].values()):
                best[number][turn, place] = scores[members].max(axis=0)
            if turn == 0:
                search.scores.append(scores)
        if turn == 0:
            search.masks = made
        if turn % 20 == 0:
            note(f"wheel {turn} of {scrambles}, {time.time() - search.started:.0f} s")

    return search


def scrambled(rings: dict[str, Ring], dealer: np.random.Generator) -> dict[str, Ring]:
    row = dealt_anew(rings[ROW].tokens, dealer)
    out = {ROW: replace(rings[ROW], tokens=row), "prstenec2": replace(rings["prstenec2"], tokens=row * 4)}
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        out[name] = replace(rings[name], tokens=dealt_anew(rings[name].tokens, dealer))

    return out


def dealt_anew(tokens: list[Word], dealer: np.random.Generator) -> list[Word]:
    """
    The signs and words of a ring in a random order; with --within every one stays on a place of its kind (a
    letter the text writes, a word, another sign).
    """
    kinds = [("word" if len(token) > 1 else "letter" if token[0] in letters_of_text else "other") if within_kinds else "" for token in tokens]
    out = list(tokens)
    for kind in set(kinds) - {"other"}:
        places = [place for place, other in enumerate(kinds) if other == kind]
        for place, source in zip(places, dealer.permutation(places)):
            out[place] = tokens[source]

    return out


def written_letters(text: Text, alphabets: dict[str, tuple[str, ...]]) -> frozenset[str]:
    """
    The signs of the wheel that the text writes at the edge of a word at least USED times.
    """
    signs = alphabets["first"]
    seen = np.bincount(np.concatenate([text.places.columns["first"], text.places.columns["last"]]), minlength=len(signs))
    return frozenset(sign for sign, times in zip(signs[:-1], seen) if times >= USED)


def labelled(rings: dict[str, Ring], alphabets: dict[str, tuple[str, ...]]) -> Labels:
    """
    For every place of every ring the sign it is as an input (single signs only) and what it gives as an
    output of every kind; -1 where it is neither.
    """
    index = {kind: {sign: place for place, sign in enumerate(signs[:-1])} for kind, signs in alphabets.items()}
    read = {name: np.array([index["first"].get(token[0], -1) if len(token) == 1 else -1 for token in ring.tokens]) for name, ring in rings.items()}
    told = {kind: {name: np.array([index[kind].get(shown_by(token, kind), -1) for token in ring.tokens]) for name, ring in rings.items()} for kind in alphabets}
    return Labels(read, told)


def shown_by(token: Word, kind: str) -> str:
    """
    What a sign or a word of a ring gives as an output: its first or last glyph; as a start or an ending a
    single sign is itself, a word gives the part word_parts cuts off it.
    """
    if kind in ("first", "last") or len(token) == 1:
        return token[0 if kind == "first" else -1]

    return said(token, kind)


def masks(blocks: list[Block], labels: Labels, family: str, size: int, told: int, kind: str) -> np.ndarray:
    """
    For every rule of the family which outputs it gives after which combination of input signs.
    """
    chosen = [block for block in blocks if block.family == family]
    inputs = len(chosen[0].read_on)
    out = np.zeros((sum(len(block.rules) for block in chosen),) + (size,) * inputs + (told,), bool)
    first = 0
    for block in chosen:
        marked = [labels.read[ring] for ring in block.read_on]
        good = [np.flatnonzero(marks >= 0) for marks in marked]
        table = block.table[np.ix_(np.arange(len(block.rules)), *good)]
        given = labels.told[kind][block.told_on][table]
        found = np.nonzero(given >= 0)
        out[(first + found[0],) + tuple(marked[place][good[place]][found[place + 1]] for place in range(inputs)) + (given[found],)] = True
        first += len(block.rules)

    return out.reshape(len(out), -1, told)


def cells_of(mask: np.ndarray) -> Cells:
    """
    The mask as two sparse tables: which outputs every pair of a rule and a combination of inputs gives, and
    which pairs belong to which rule.
    """
    rules, contexts, told = mask.shape
    rule, context, sign = np.nonzero(mask)
    pair, which = np.unique(rule * contexts + context, return_inverse=True)
    given = sparse.csr_matrix((np.ones(len(rule), np.float32), (which, context * told + sign)), shape=(len(pair), contexts * told))
    by_rule = sparse.csr_matrix((np.ones(len(pair), np.float32), (pair // contexts, np.arange(len(pair)))), shape=(rules, len(pair)))
    return Cells(given, by_rule, pair % contexts)


def scored(cells: Cells, counts: Counts) -> np.ndarray:
    """
    Hits minus expected hits over their spread, for every rule and text. The spread is counted per
    combination of inputs: with n places and e expected hits there, e (1 - e / n).
    """
    seen, expected = cells.given @ counts.seen, cells.given @ counts.expected
    spread = expected * (1 - expected / counts.sizes[cells.context])
    return (cells.by_rule @ (seen - expected)) / np.sqrt(cells.by_rule @ spread + 1)


def show_controls(controls: list[Control], texts: list[Text], search: Search, blocks: list[Block]) -> None:
    print("## Kontrola se známou odpovědí\n")
    print(f"Text ruky {PLANTED_HAND} ({STACK_NAMES[PLANTED_STACK]}), do kterého je pravidlo vepsané: na daném podílu míst, kde se pravidlo dá uplatnit, je slovo vyměněné za slovo téže stránky, které začíná tak, jak pravidlo říká; zbytek textu i s jeho skutečným švem zůstává. „Nalezeno“ je nejlepší pravidlo té části rodiny; podíl je, kolik zamíchaných kol má nejlepší pravidlo stejně dobré nebo lepší.\n")
    print("| zasazené pravidlo | zasazeno na podílu použitelných míst | vyměněných slov (použitelných míst) | nejlepší nalezené pravidlo | trefa | odchylek | zamíchaná kola stejně nebo líp |")
    print("|---|---|---|---|---|---|---|")
    for control in controls:
        column = texts.index(control.text)
        part = list(search.parts[RELATIONS[control.relation].family]).index(control.part)
        members = search.parts[RELATIONS[control.relation].family][control.part]
        found = rules_of(blocks, RELATIONS[control.relation].family)[members[search.scores[control.relation][members, column].argmax()]]
        best = search.best[control.relation][:, part, column]
        hit = "–" if not control.rule else "ano" if found == control.rule else "ne"
        print(f"| {control.rule or 'žádné (' + control.text.name + '), část: ' + control.part} | {czech(control.share * 100, 0)} % | {czech(control.swapped * 100, 1)} % ({czech(control.usable * 100, 0)} %) | {found} | {hit} | {czech(best[0], 1)} | {rarity(best)} |")
    print()


def rarity(best: np.ndarray) -> str:
    share = np.mean(best[1:] >= best[0])
    return f"pod {czech(100 / (len(best) - 1), 1)} %" if share == 0 else f"{czech(share * 100, 1)} %"


def show_manuscript(texts: list[Text], search: Search, blocks: list[Block], scrambles: int) -> list[tuple[float, float, int, str]]:
    """
    For every relation and part of the family the share of scrambled wheels whose best rule is at least as
    good as that of the real wheel, in every text; the same over all texts of the row; and whether there are
    more rare shares than chance gives. Returns the rows of the table, the rarest first.
    """
    columns = [place for place, text in enumerate(texts) if text.group == "rukopis"]
    print("## Rukopis: skutečné pořadí znaků na kole proti zamíchanému\n")
    if within_kinds:
        print(f"**Přísnější nula:** znaky se rozdávají jen mezi místa znaků téhož druhu (písmena, která text píše: {' '.join(f'`{sign}`' for sign in sorted(letters_of_text))}; slova; ostatní znaky zůstávají stát).\n")
    print(f"V každém políčku: kolik z {scrambles} kol se znaky rozdanými znovu má nejlepší pravidlo aspoň tak dobré jako skutečné kolo (v procentech; malé číslo = skutečné pořadí je zvláštní). Šest čísel je šest podob textu: " + " / ".join(STACK_NAMES.values()) + ". Poslední dva sloupce jsou řádek vcelku: průměr jeho políček a kolik zamíchaných kol (každé měřené proti ostatním stejně) má průměr stejný nebo menší.\n")
    print("| vztah | část rodiny | " + " | ".join(f"ruce {hands}" for hands in HANDS) + " | průměr řádku | zamíchaná kola s průměrem stejným nebo menším |")
    print("|---|---|" + "---|" * (len(HANDS) + 2))
    rows, every = [], []
    for number, relation in enumerate(RELATIONS):
        for part, name in enumerate(search.parts[relation.family]):
            among = as_good(search.best[number][:, part][:, columns])
            every.append(among)
            mean = among.mean(axis=1)
            rows.append((float(np.mean(mean[1:] <= mean[0])), float(mean[0]), number, name))
            cells = [" / ".join(czech(among[0, place] * 100, 0) for place, column in enumerate(columns) if texts[column].name.startswith(hands + "|")) for hands in HANDS]
            print(f"| {relation.name} | {name} | " + " | ".join(cells) + f" | {czech(mean[0] * 100, 0)} % | {czech(rows[-1][0] * 100, 1)} % |")

    shares = np.concatenate(every, axis=1)
    rare = (shares < RARE).sum(axis=1)
    print(f"\nPolíček: {shares.shape[1]}. Pod {czech(RARE * 100, 0)} % jich má skutečné kolo {rare[0]}; zamíchaná kola v průměru {czech(rare[1:].mean(), 1)}, nejvíc {rare[1:].max()}; stejně nebo víc než skutečné kolo jich má {czech(np.mean(rare[1:] >= rare[0]) * 100, 1)} % zamíchaných kol.")
    print(f"Řádků: {len(rows)}. Řádků, kde má průměr stejný nebo menší méně než {czech(RARE * 100, 0)} % zamíchaných kol: {sum(1 for row in rows if row[0] < RARE)} (náhodou by jich bylo asi {czech(len(rows) * RARE, 1)}).\n")

    print("### Nejlepší pravidlo švu v každém textu\n")
    print("Vztah „" + RELATIONS[0].name + "“. V závorce odchylky a podíl zamíchaných kol.\n")
    print("| ruce | podoba textu | " + " | ".join(search.parts["two"]) + " |")
    print("|---|---|" + "---|" * len(search.parts["two"]))
    rules = rules_of(blocks, "two")
    for column in columns:
        hands, stack = texts[column].name.split("|")
        cells = [f"{rules[members[search.scores[0][members, column].argmax()]]} ({czech(search.best[0][0, part, column], 1)}; {rarity(search.best[0][:, part, column])})" for part, members in enumerate(search.parts["two"].values())]
        print(f"| {hands} | {STACK_NAMES[stack]} | " + " | ".join(cells) + " |")
    print()
    return sorted(rows)


def as_good(best: np.ndarray) -> np.ndarray:
    """
    For every wheel and text the share of the other wheels whose best rule is at least as good.
    """
    ordered = np.sort(best, axis=0)
    worse = np.array([np.searchsorted(ordered[:, column], best[:, column]) for column in range(best.shape[1])]).T
    return (len(best) - worse - 1) / (len(best) - 1)


def show_strongest(rows: list[tuple[float, float, int, str]], texts: list[Text], search: Search, blocks: list[Block], counts: list[Counts], alphabets: dict[str, tuple[str, ...]], dealer: np.random.Generator) -> None:
    """
    The three rarest rows of the table, each in the text where it is rarest, with its rule, what the rule
    catches, and the same rule counted again with the outputs dealt anew in the text; and the best step rule
    of the seam for hands 1, 2 and 3.
    """
    columns = [place for place, text in enumerate(texts) if text.group == "rukopis"]
    print("## Tři nejvzácnější řádky tabulky zblízka\n")
    print(f"Vybrané z {len(rows)} řádků podle posledního sloupce; ten je tedy třeba násobit {len(rows)}. U každého je vypsaný text, ve kterém je řádek nejvzácnější.\n")
    for share, mean, number, name in rows[:3]:
        part = list(search.parts[RELATIONS[number].family]).index(name)
        column = min(columns, key=lambda column: (np.mean(search.best[number][1:, part, column] >= search.best[number][0, part, column]), -search.best[number][0, part, column]))
        floor = max(share, 1 / (len(search.best[number]) - 1))
        less = "" if share else "méně než "
        print(f"**{RELATIONS[number].name}; {name}.** Průměr řádku {czech(mean * 100, 0)} %, zamíchaná kola s průměrem stejným nebo menším {less}{czech(floor * 100, 1)} %, krát {len(rows)} řádků {less}{czech(min(1, floor * len(rows)) * 100, 1)} %.\n")
        detail(number, name, column, texts, search, blocks, counts, alphabets, dealer)

    print("## Nejlepší krok po prstenci pro šev u rukou 1, 2 a 3\n")
    for hands in ("1", "2", "3"):
        column = next(place for place in columns if texts[place].name == f"{hands}|written")
        detail(0, STEPPED, column, texts, search, blocks, counts, alphabets, dealer)


def followed(number: int, name: str, rings: dict[str, Ring], blocks: list[Block], alphabets: dict[str, tuple[str, ...]], counts: Counts, texts: list[Text], shuffled: list[Text], dealer: np.random.Generator) -> None:
    """
    One relation and one part of the family against FOLLOWED scrambled wheels: every text, every hand over its
    six forms, and all texts together; the best rule of the real wheel in every text; and the same count on
    shuffled texts, where nothing is to be found.
    """
    relation = RELATIONS[number]
    chosen = [block for block in blocks if block.family == relation.family and name in block.parts]
    rules = [rule for block in chosen for rule in block.rules]
    columns = [place for place, text in enumerate(texts) if text.group == "rukopis"]
    empty = counted(relation, shuffled, alphabets)
    only = Counts(np.hstack([counts.seen[:, columns], empty.seen]), np.hstack([counts.expected[:, columns], empty.expected]), np.hstack([counts.sizes[:, columns], empty.sizes]))
    best = np.zeros((FOLLOWED + 1, len(columns) + len(shuffled)))
    named: list[str] = []
    for turn in range(FOLLOWED + 1):
        labels = labelled(rings if turn == 0 else scrambled(rings, dealer), alphabets)
        scores = scored(cells_of(masks(chosen, labels, relation.family, len(alphabets["first"]), len(alphabets[relation.kind]), relation.kind)), only)
        best[turn] = scores.max(axis=0)
        if turn == 0:
            named = [rules[rule] for rule in scores.argmax(axis=0)]

    among = as_good(best)
    in_shuffled = among[0, len(columns) :]
    print(f"**{relation.name}; {name}** ({len(rules)} pravidel).\n")
    print("| ruce | " + " | ".join(STACK_NAMES.values()) + " | průměr šesti podob | zamíchaná kola s průměrem stejným nebo menším |")
    print("|---|" + "---|" * (len(STACK_NAMES) + 2))
    for hands in HANDS:
        own = [place for place, column in enumerate(columns) if texts[column].name.startswith(hands + "|")]
        mean = among[:, own].mean(axis=1)
        print(f"| {hands} | " + " | ".join(f"{czech(among[0, place] * 100, 2)} %" for place in own) + f" | {czech(mean[0] * 100, 1)} % | {czech(np.mean(mean[1:] <= mean[0]) * 100, 2)} % |")
    print()
    for label, groups in ((f"Všech {len(columns)} textů", HANDS), ("Jen ruce 1, 2, 3 a 5, každá zvlášť (texty „123“ jsou sjednocení rukou 1 až 3)", ("1", "2", "3", "5")), ("Jen ruce 1, 2 a 3, každá zvlášť", ("1", "2", "3"))):
        own = [place for place, column in enumerate(columns) if texts[column].name.split("|")[0] in groups]
        mean = among[:, own].mean(axis=1)
        print(f"- {label}: průměr {czech(mean[0] * 100, 1)} %; zamíchaná kola s průměrem stejným nebo menším: {czech(np.mean(mean[1:] <= mean[0]) * 100, 2)} % ({int(np.sum(mean[1:] <= mean[0]))} z {FOLLOWED}).")
    print()
    print(f"Totéž na {len(shuffled)} zamíchaných textech (ruka {PLANTED_HAND}, slova stránky v náhodném pořadí), kde není co najít: podíly " + " / ".join(czech(share * 100, 0) for share in sorted(in_shuffled)) + f" %; průměr {czech(in_shuffled.mean() * 100, 0)} %, pod {czech(RARE * 100, 0)} % {int((in_shuffled < RARE).sum())} z {len(shuffled)}.\n")
    print("Nejlepší pravidlo skutečného kola v každém textu (" + " / ".join(STACK_NAMES.values()) + "):\n")
    for hands in HANDS:
        print(f"- ruce {hands}: " + " / ".join(named[place] for place, column in enumerate(columns) if texts[column].name.startswith(hands + "|")))
    print()


def detail(number: int, name: str, column: int, texts: list[Text], search: Search, blocks: list[Block], counts: list[Counts], alphabets: dict[str, tuple[str, ...]], dealer: np.random.Generator) -> None:
    relation = RELATIONS[number]
    members = search.parts[relation.family][name]
    part = list(search.parts[relation.family]).index(name)
    rule = members[search.scores[number][members, column].argmax()]
    mask = search.masks[relation.family, relation.kind][rule]
    seen = counts[number].seen[:, column].reshape(mask.shape)
    expected = counts[number].expected[:, column].reshape(mask.shape)
    hands, stack = texts[column].name.split("|")
    dealt = recounted(relation, texts[column].places, mask, len(alphabets["first"]), dealer)
    floor = max(dealt, 1 / RECOUNTS)
    print(f"- **Ruce {hands}, {STACK_NAMES[stack]}.** Pravidlo: {rules_of(blocks, relation.family)[rule]}.")
    print(f"- Zásahů {seen[mask].sum():.0f}, čekaných {czech(expected[mask].sum(), 1)}, odchylek {czech(search.best[number][0, part, column], 1)}; zamíchaná kola stejně nebo líp: {rarity(search.best[number][:, part, column])}.")
    print(f"- Totéž pravidlo s výstupy rozdanými znovu v textu ({RECOUNTS}krát): stejně nebo víc zásahů v {'' if dealt else 'méně než '}{czech(floor * 100, 2)} %; krát {len(members)} pravidel té části {'' if dealt else 'méně než '}{czech(min(1, floor * len(members)) * 100, 1)} %.")
    print("- Co pravidlo chytá (vstupy → výstup: viděno, čekáno): " + "; ".join(caught(mask, seen, expected, relation, alphabets)) + ".\n")


def recounted(relation: Relation, places: Places, mask: np.ndarray, size: int, dealer: np.random.Generator) -> float:
    """
    The share of deals of the outputs (inside the page, and inside the read input when there is a state) in
    which the rule hits at least as often as in the text.
    """
    context, output, stratum = laid(relation, places, size)
    real = mask[context, output].sum()
    grouped = np.argsort(stratum, kind="stable")
    least = 0
    for _ in range(RECOUNTS):
        dealt = np.empty_like(output)
        dealt[grouped] = output[np.lexsort((dealer.random(len(output)), stratum))]
        least += mask[context, dealt].sum() >= real

    return least / RECOUNTS


def caught(mask: np.ndarray, seen: np.ndarray, expected: np.ndarray, relation: Relation, alphabets: dict[str, tuple[str, ...]]) -> list[str]:
    signs, told = alphabets["first"], alphabets[relation.kind]
    cells = sorted(zip(*np.nonzero(mask)), key=lambda cell: -(seen[cell] - expected[cell]))
    shown = []
    for context, sign in dict.fromkeys(cells[:SHOWN] + cells[-2:]):
        inputs = np.unravel_index(context, (len(signs),) * len(relation.inputs))
        shown.append(f"`{' '.join(signs[place] for place in inputs)}` → `{told[sign]}`: {seen[context, sign]:.0f}, {czech(expected[context, sign], 1)}")

    return shown


def show_leaves(leaves: list[tuple[Text, Pages, list[str]]], texts: list[Text], search: Search, blocks: list[Block], alphabets: dict[str, tuple[str, ...]], deals: int, dealer: np.random.Generator) -> None:
    """
    The leaves with a column: the sign before the line as the input or as the state. Two nulls: the scrambled
    wheels, and the signs of the column dealt anew among the lines.
    """
    print("## Listy se sloupcem znaků: f66r a f49v\n")
    print(f"Znak před řádkem jako vstup nebo jako stav. Dvě nuly: kola se znaky rozdanými znovu, a znaky sloupce rozdané znovu mezi řádky ({deals}krát, na každém rozdání celé hledání).\n")
    print("| list a co se čte | vztah | část rodiny | míst | nejlepší pravidlo | odchylek | zamíchaná kola stejně nebo líp | znaky rozdané znovu stejně nebo líp |")
    print("|---|---|---|---|---|---|---|---|")
    asked = [number for number, relation in enumerate(RELATIONS) if "line" in relation.inputs]
    for text, lines, signs in leaves:
        column = texts.index(text)
        dealt = []
        for _ in range(deals):
            order = dealer.permutation(len(signs))
            again = [signs[place] for place in order]
            dealt.append(Text("", "", places_of([[[(sign,), line[1]] for sign, line in zip(again, lines)] if "první slovo" in text.name else lines], alphabets, [again])))

        for number in asked:
            relation = RELATIONS[number]
            places = len(laid(relation, text.places, len(alphabets["first"]))[0])
            if "první slovo" in text.name and relation.family != "two":
                continue

            scores = scored(cells_of(search.masks[relation.family, relation.kind]), counted(relation, dealt, alphabets))
            for part, (name, members) in enumerate(search.parts[relation.family].items()):
                best = search.best[number][:, part, column]
                rule = rules_of(blocks, relation.family)[members[search.scores[number][members, column].argmax()]]
                among = np.mean(scores[members].max(axis=0) >= best[0])
                print(f"| {text.name} | {relation.name.replace('první znak řádku', 'znak sloupce')} | {name} | {places} | {rule} | {czech(best[0], 1)} | {rarity(best)} | {czech(among * 100, 1)} % |")
    print()


def column_words_on_ring(rings: dict[str, Ring], alphabets: dict[str, tuple[str, ...]], dealer: np.random.Generator) -> None:
    """
    The column of words of f66r laid on ring 4 as I70 found it (word j on the item I70_START - j), and the
    signs of the column that stand beside every word. Three questions, each against the signs (or the lines)
    dealt anew.
    """
    rows = leaf.read_rows()
    signs = [same(shown_sign(row.text)) for row in rows["znak"]]
    lines = [[same_word(glyphs(word)) for word in words] for _, words in leaf.read_lines()]
    line_of = dict(sign_lines(rows))
    firsts = [min(range(len(signs)), key=lambda place: abs(rows["znak"][place].middle - word.middle)) for word in rows["slovo"]]
    word_of = np.array([sum(1 for first in firsts if first <= place) - 1 for place in range(len(signs))])
    fourth, disc = rings["prstenec4"], rings["prstenec2"]
    item = (I70_START - word_of) % len(fourth.tokens)
    label = np.array([token[0] for token in disc.tokens])
    column = np.array(signs)
    print("## Sloupec slov f66r na čtvrtém prstenci (I70) a znaky vedle slov\n")
    print(f"Slovo sloupce leží na položce čtvrtého prstence, na kterou vyšlo v I70 (od místa {I70_START} proti směru hodin); znaky sloupce patří ke slovu, vedle kterého stojí.\n")

    turns = np.arange(360)
    against = label[cell_of(disc, fourth.middles[item][None, :] - turns[:, None])]
    real = (against == column[None, :]).sum(axis=1)
    dealt = np.array([(against == dealer.permutation(column)[None, :]).sum(axis=1).max() for _ in range(RECOUNTS)])
    print(f"- **Jedno pootočení řady, při kterém znaky sloupce stojí proti položkám svých slov** (360 pootočení po stupni): nejlíp {real.max()} z {len(column)} znaků při {turns[real.argmax()]}°; se znaky rozdanými znovu v průměru {czech(dealt.mean(), 1)}, stejně nebo víc v {czech(np.mean(dealt >= real.max()) * 100, 1)} %.")

    with_line = [place for place in range(len(signs)) if line_of[place] is not None]
    outputs = {"první znak řádku": [lines[line_of[place]][0][0] for place in with_line], "poslední znak prvního slova řádku": [lines[line_of[place]][0][-1] for place in with_line], "první znak druhého slova řádku": [lines[line_of[place]][1][0] for place in with_line]}
    pointers = np.arange(0, 360, TURN)
    shown = [[set() for _ in with_line] for _ in pointers]
    for at, place in enumerate(with_line):
        for slot in np.flatnonzero(label == column[place]):
            read = label[cell_of(disc, pointers - (fourth.middles[item[place]] - disc.middles[slot]))]
            for pointer, sign in enumerate(read):
                shown[pointer][at].add(sign)

    fits = {name: np.array([[[sign in options for sign in output] for options in under] for under in shown]) for name, output in outputs.items()}
    own = np.arange(len(with_line))
    real = {name: table[:, own, own].sum(axis=1) for name, table in fits.items()}
    best = max(real, key=lambda name: real[name].max())
    orders = [dealer.permutation(len(with_line)) for _ in range(RECOUNTS)]
    dealt = np.array([max(table[:, own, order].sum(axis=1).max() for table in fits.values()) for order in orders])
    print(f"- **Řada natočená tak, aby znak sloupce stál proti položce svého slova; výstup je znak řady pod pevným ukazatelem** ({len(pointers)} poloh ukazatele, tři výstupy, {len(with_line)} řádků): nejlíp {real[best].max()} zásahů ({best}, ukazatel na {pointers[real[best].argmax()]}°); s řádky rozdanými znovu mezi znaky ({RECOUNTS}krát, celé hledání) v průměru {czech(dealt.mean(), 1)}, stejně nebo víc v {czech(np.mean(dealt >= real[best].max()) * 100, 1)} %.")

    groups = [[signs[place] for place in range(len(signs)) if word_of[place] == word] for word in range(len(firsts))]
    words = [same_word(glyphs(row.text)) for row in rows["slovo"]]
    single = np.array([token[0] if len(token) == 1 else "" for token in fourth.tokens])
    real = aligned_pairs(groups, words, label, single, disc, fourth)
    dealt = np.array([len(aligned_pairs([groups[place] for place in dealer.permutation(len(groups))], words, label, single, disc, fourth)) for _ in range(RECOUNTS)])
    hits = ", ".join(f"`{''.join(words[word])}` se znaky `{' '.join(groups[word])}`" for word in real)
    print(f"- **„Nastav kolo tak, aby dva znaky vedle slova stály proti sobě“** (první znak skupiny na řadě, druhý ve čtvrtém prstenci, nebo obráceně; pak se čte znak řady proti položce slova): slovo tím znakem začíná nebo končí u {len(real)} slov z {sum(1 for group in groups if len(group) > 1)} se dvěma a více znaky ({hits}); se skupinami znaků rozdanými znovu mezi slova v průměru {czech(dealt.mean(), 2)}, stejně nebo víc v {czech(np.mean(dealt >= len(real)) * 100, 1)} %.\n")


def aligned_pairs(groups: list[list[str]], words: list[Word], label: np.ndarray, single: np.ndarray, disc: Ring, fourth: Ring) -> list[int]:
    """
    The words that start or end with a sign of the row standing against their item of ring 4 when the row is
    turned so that one of the first two signs beside the word (found on the row) stands against the other
    (found on ring 4).
    """
    found = []
    for word, (group, written) in enumerate(zip(groups, words)):
        if len(group) < 2:
            continue

        item = fourth.middles[(I70_START - word) % len(fourth.tokens)]
        read = set()
        for on_row, on_fourth in ((group[0], group[1]), (group[1], group[0])):
            for slot in np.flatnonzero(label == on_row):
                for other in np.flatnonzero(single == on_fourth):
                    read.add(label[cell_of(disc, np.array([item - (fourth.middles[other] - disc.middles[slot])]))[0]])
        if written[0] in read or written[-1] in read:
            found.append(word)

    return found


def note(text: str) -> None:
    print(text, file=sys.stderr, flush=True)


@dataclass
class Ring:
    name: str
    tokens: list[Word]
    middles: np.ndarray
    edges: np.ndarray


@dataclass
class Block:
    family: str
    read_on: tuple[str, ...]
    told_on: str
    table: np.ndarray
    rules: list[str]
    parts: dict[str, list[int]]


@dataclass(frozen=True)
class Relation:
    name: str
    family: str
    inputs: tuple[str, ...]
    output: str
    kind: str


@dataclass(eq=False)
class Places:
    page: np.ndarray
    columns: dict[str, np.ndarray]


@dataclass(eq=False)
class Text:
    name: str
    group: str
    places: Places


@dataclass
class Control:
    text: Text
    relation: int
    part: str
    rule: str
    share: float
    swapped: float
    usable: float


@dataclass
class Counts:
    seen: np.ndarray
    expected: np.ndarray
    sizes: np.ndarray


@dataclass
class Cells:
    given: sparse.csr_matrix
    by_rule: sparse.csr_matrix
    context: np.ndarray


@dataclass
class Labels:
    read: dict[str, np.ndarray]
    told: dict[str, dict[str, np.ndarray]]


@dataclass
class Search:
    started: float
    best: list[np.ndarray]
    scores: list[np.ndarray]
    masks: dict[tuple[str, str], np.ndarray]
    parts: dict[str, dict[str, np.ndarray]]


COLUMNS = ("line", "last_prev", "first_prev", "last_before", "own_first", "first", "last", "prefix", "ending")
FAMILIES = {"two": "jeden vstup", "state": "stav a vstup", "kept": "zarovnání, které vydrží"}
RELATIONS = (
    Relation("šev: poslední znak předchozího slova → první znak slova", "two", ("last_prev",), "first", "first"),
    Relation("poslední znak předchozího slova → poslední znak slova", "two", ("last_prev",), "last", "last"),
    Relation("poslední znak předchozího slova → začátek slova", "two", ("last_prev",), "prefix", "prefix"),
    Relation("poslední znak předchozího slova → koncovka slova", "two", ("last_prev",), "ending", "ending"),
    Relation("první znak řádku → první znak slova", "two", ("line",), "first", "first"),
    Relation("první znak řádku → poslední znak slova", "two", ("line",), "last", "last"),
    Relation("první znak řádku → začátek slova", "two", ("line",), "prefix", "prefix"),
    Relation("první znak řádku → koncovka slova", "two", ("line",), "ending", "ending"),
    Relation("první znak slova → poslední znak téhož slova", "two", ("own_first",), "last", "last"),
    Relation("stav první znak řádku; poslední znak předchozího slova → první znak slova", "state", ("line", "last_prev"), "first", "first"),
    Relation("stav první znak řádku; první znak slova → jeho poslední znak", "state", ("line", "own_first"), "last", "last"),
    Relation("stav poslední znak slova o dvě zpět; poslední znak předchozího slova → první znak slova", "state", ("last_before", "last_prev"), "first", "first"),
    Relation("konec slova před ním proti začátku slova; konec slova → první znak dalšího slova", "kept", ("last_before", "first_prev", "last_prev"), "first", "first"),
)

if __name__ == "__main__":
    main()
