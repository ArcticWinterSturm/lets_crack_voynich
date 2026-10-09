"""
Play 4, nothing measured: is the sign before a line (the column of f66r, the column of f49v) the same thing
as the last glyph of the word before? If the last glyph of a word resets the wheel for the next word and
the sign of the line does the same for the first word, the pair (sign, first glyph of the first word of its
line) should be a pair the seam of the text likes.

For every line: the sign, the first word, and how the text of the hand takes the pair (f66r: language B,
the leaf is hand 5; f49v: hand 1). The same for the last word of the line ABOVE against the first word
(the seam across the line break, to see what the sign adds). Counted: pairs liked (+, ++), avoided (-, --),
about chance (=), not said (?: a sign the text does not end words with, or too rare).

Beside the count the same with the signs moved down by 1 to n - 1 lines: how cheap a fit is.

Signs: air is taken as r, sh as sh; 169, 172, 195, x, c, 164 and the reversed c say nothing (no word ends
so); 2 of f49v is tried as r and as s.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sevlib
from lines import GLYPHS

F66R = """
y    pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals
o    sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd
s    ykshedy chady cthdy qokees cheeo okchody chekeey chedy chckhy
sh   shdy qotedy chdy chedy qotedal chcpheor ykady dar qoteykolar
y    qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
d    ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin
o    dsheol okaiin sheodaiin
f    tocpheey dol kchody qokeody qokshy qopaiin dairykodas okyd
169  dsholdaiir dalky shky qoky shekair choty dar okeey shdy ykol
x    qocheky shcthy dalalshedy chetarsheod shokaiir chckhhy dard
air  shor sheodal sholdy qokchedy qopchy qotychedaiir cheeskardy
d    qokchey qokaiir cheky daly daiin dalshedy chedy lkar ol okedy
sh   ol cheeky daiir chky axor akariy daiin
y    pchof sholfordaiin qotar otalor fchedyr chedy dar odair ofaram
f    dalcheeeky sheol dairody chekchy shed ykesho l lor sheorcheal
f    dor shedy okar shedy kcheody chxar daly fchdar cheoraly ry
y    shor shckheody dalshedy qokoralshes
d    psheody cfhol shofol okeody qokaldy ytarody shedy shedy dair
s    sairol daiin daiin dal dol cheody dairaly dairal dolarshydor
f    tosheo qokaldy oky ol kcheeky qoky dary okees oly
c    todeeey keody chdy keody shedy shekeefy chdy sheol shol kedy daly
172  saiir cheol kal sheody chcthedy dal shol qokeody chody kechody
x    sshedy oteedy ykeeody sheocthy olldlshedy chokeey chekey chey
o    ysheeod qoteeod qotolqoky chckhedy shey dcheol cheky cheodor
195  ydaiin shedy otchedy oteochey tolchedy lsheody qokydaiin otam
l    tcheo sheor oteody lpcheesolar alkey otey ltsholy shecthy rol
r    daiin sheol qocthedy qokedy lchey qokaly shcthy qotal otchdy
t    qokey ar olkeol qokal cheoky ykchdy chody sheody qoky ldy
o    dor aiin sheeol lshedy lchedy cheedy shekol dalol lodaiin
x    sheol oteeyldaiin okalchedy pchedy kody qotchedy cphedy
p    daiin shey qoteoly raiin sheedy shcthy lkeol qokol dkar
d    lchey lkeedy chety shekaly shckhar
"""
F66R_PARAGRAPHS = (0, 7, 13, 17, 20)

F49V = """
f    kshor shol cphokchol chcfhhy
o    qokchy qokchod sho ckhy
r    chotchy chcthy cthey koddy
y    okeodsho chotshol dam
e    shol shodaiin qotchar
C    qotchy chokchy choky
k    chotchy chodaiin dan
s    qoteees cheo daiindol
p    ochor sheeod ksheodl
o    qoksho daiin shckhydar
2    dchol cthol daiin choky
y    ochokeey ckhey daiin dain chokag
e    qokeol chokeeody otol kchos chol daiin
C    fchochor shol tchol opcheodal dchsy chotchy
164  dcho d chol chokchodaiin chokchy tchol okchokol
p    tchotchey chokeeodol rcheey otchodar dcho dchog
o    shocho oaiin sheo choty
2    qotcho cheol chols chochcthey dcheol chotchody
y    chokeo sho cheor cheokchet chor daiindy daiin qokg
e    oaiin chy daiin chol chaiin kshardy chokchy
C    qokeaiin cheo chor choteey kcheol dain cho daisin
d    chokaiin cho dls chariin daiin chain dy chetcho dy
y    oaiin cheky cho rchseesy kchor sol chctho s
e    qotcheol chey chor chokaly chordal chaiind
k    chol chor ches chkalchy chokeeoky chokoran
y    ykchokeo r cheey daiin
"""
F49V_PARAGRAPHS = (0, 13, 17)
AS_END = {"air": "r", "169": None, "172": None, "195": None, "x": None, "c": None, "164": None, "C": None}


def read(block: str) -> list[tuple[str, list[str]]]:
    return [(line.split()[0], line.split()[1:]) for line in block.strip().splitlines()]


def first_glyph(word: str) -> str:
    return GLYPHS.findall(word)[0]


def last_glyph(word: str) -> str:
    return GLYPHS.findall(word)[-1]


def count(table, pairs: list[tuple[str | None, str]]) -> dict[str, int]:
    found = {"+": 0, "-": 0, "=": 0, "?": 0}
    for last, first in pairs:
        if last is None:
            found["?"] += 1
            continue
        found[sevlib.mark(table, last, first)[0]] += 1
    return found


def play(name: str, leaf: list[tuple[str, list[str]]], paragraphs: tuple[int, ...], chosen: str, two: str | None = None) -> None:
    table = sevlib.seam(chosen)
    signs = [AS_END.get(sign, sign) if sign != "2" else two for sign, _ in leaf]
    firsts = [first_glyph(words[0]) for _, words in leaf]
    stripped = [first_glyph(words[0][1:]) if at in paragraphs and words[0][0] in "ptkf" else firsts[at] for at, (_, words) in enumerate(leaf)]
    print(f"## {name}, seam of {chosen}" + (f", 2 read as {two}" if two else ""))
    for at, (sign, words) in enumerate(leaf):
        end = signs[at]
        said = sevlib.mark(table, end, firsts[at]) if end else "?"
        share = f"{sevlib.share(table, end, firsts[at]):.0f} %" if end else ""
        above = ""
        if at and at not in paragraphs:
            last = last_glyph(leaf[at - 1][1][-1])
            above = f"   line above ends -{last}: {sevlib.mark(table, last, firsts[at])}"
        head = " (paragraph)" if at in paragraphs else ""
        print(f"  {at + 1:>2} {sign:<4} -> {firsts[at]:<3} {words[0]:<14} {said:<3} {share:<5}{head}{above}")
    for said, column in (("first glyph as written", firsts), ("tall sign of the paragraph taken off", stripped)):
        own = count(table, list(zip(signs, column)))
        print(f"  {said}: liked {own['+']}, avoided {own['-']}, about chance {own['=']}, not said {own['?']}")
        moved = []
        for shift in range(1, len(leaf)):
            other = count(table, [(signs[(at - shift) % len(leaf)], column[at]) for at in range(len(leaf))])
            moved.append((other["+"], other["-"]))
        liked = sorted(found[0] for found in moved)
        avoided = sorted(found[1] for found in moved)
        print(f"    signs moved by 1 to {len(leaf) - 1} lines: liked {liked[0]} to {liked[-1]} (middle {liked[len(liked) // 2]}), avoided {avoided[0]} to {avoided[-1]} (middle {avoided[len(avoided) // 2]})")
        print(f"    moved signs with at least as many liked: {sum(1 for found in liked if found >= own['+'])} of {len(liked)}")
    above = [(last_glyph(leaf[at - 1][1][-1]), firsts[at]) for at in range(1, len(leaf)) if at not in paragraphs]
    across = count(table, above)
    print(f"  last glyph of the line above -> first glyph: liked {across['+']}, avoided {across['-']}, about chance {across['=']}, not said {across['?']} (of {len(above)})")
    print()


def main() -> None:
    play("f66r", read(F66R), F66R_PARAGRAPHS, "podoba B")
    play("f49v", read(F49V), F49V_PARAGRAPHS, "ruka 1", "r")
    play("f49v", read(F49V), F49V_PARAGRAPHS, "ruka 1", "s")


if __name__ == "__main__":
    main()
