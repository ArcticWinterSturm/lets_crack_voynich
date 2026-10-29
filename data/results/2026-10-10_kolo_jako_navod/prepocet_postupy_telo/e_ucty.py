"""
The headline numbers of procedures 3 and 4 of the report "postupy", counted a second time from the wheel as the
project reads it and from the text.

Each block prints one claim of the report as I count it:
 1 the arcs of the words of rings 1, 3 and 4 in the order of the ring (the two rows 3 3 2 2 1 0 of ring 3);
 2 the words of rings 1 and 3 with ee or eee and whether a mark stands right before them;
 3 words with e and words with a in the first and in the last quarter (the copy of the row above the word);
 4 f or p of an item against the half of the row above it;
 5 the gallows of the inscriptions of the centre, written along the circle and as a ray;
 6 the gallows before a bench and the bench with a plume on the rings;
 7 the gallows on the rays of the four signs 171 of the row with the inner disc turned by 64.0 and by 157.1;
 8 the steps of the count of arcs between neighbours inside a line, by hand, in the forms of the corpus, with
   the words of every line in a new order as the null (SHUFFLES times, the words of a line stay in the line);
 9 the same steps in the circular texts of the book other than f57v.
The arcs: e is one, a bench and a gallows written into a bench two (telo.arcs). Nothing is merged; the layers
of the corpus are named with every number.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import telo
import corpus
import random
import b_paprsky
import f57v_drawing as drawing
import f57v_reading as reading
import f57v_virtual_wheel as virtual

QUARTERS = (304.3, 44.7, 134.1, 219.1)
SHUFFLES = 200
SEED = 20261011
FORMS = (("jak je psán", ()), ("bez šumu a znaků řádku", ("noise", "letters")), ("řez na samostatná slova", ("noise", "letters", "standing")), ("bucket", ("noise", "letters", "bucket")))
HANDS = "123"
DESCENT = (3, 2, 1, 0)


def main() -> None:
    wheel = telo.wheel()
    rings(wheel)
    long_runs(wheel)
    quarters(wheel)
    halves(wheel)
    centre()
    clothes(wheel)
    rays_of_171(wheel)
    steps_in_text()
    steps_in_circles()


def quarter_of(angle: float) -> int:
    return max(place for place in range(4) if (angle - QUARTERS[0]) % 360 >= (QUARTERS[place] - QUARTERS[0]) % 360)


def words_of(wheel, name: str) -> list:
    return [item for item in wheel.standing(name) if not b_paprsky.is_mark(item.text) or (name == "prstenec4" and item.text == "ar")]


def rings(wheel) -> None:
    print("## 1 obloučky slov prstenců v pořadí prstence (lavice 2 | lavice 0 | vysoký znak)")
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        found = words_of(wheel, name)
        print(f"{virtual.SAID[name]}: {len(found)} slov")
        print("   " + " ".join(f"{item.text}" for item in found))
        print("   lavice 2: " + " ".join(str(telo.arcs(telo.glyphs(item.text))) for item in found))
        print("   lavice 0: " + " ".join(str(telo.arcs(telo.glyphs(item.text), 0)) for item in found))
        print("   vysoký:   " + " ".join("".join(telo.gallows_of(telo.glyphs(item.text))) or "-" for item in found))
    print()


def long_runs(wheel) -> None:
    print("## 2 slova prstenců 1 a 3 s ee nebo eee a co stojí hned před nimi")
    after_mark = with_run = 0
    plain_after_mark = plain = 0
    for name in telo.RING_WORDS:
        ring = wheel.standing(name)
        for place, item in enumerate(ring):
            if b_paprsky.is_mark(item.text):
                continue
            before = ring[place - 1] if place else None
            mark_before = before is None or b_paprsky.is_mark(before.text)
            long = "ee" in item.text
            if long:
                with_run += 1
                after_mark += mark_before
                print(f"   {virtual.SAID[name]} {item.text:<10} před ním {'čára začátku' if before is None else before.text} ({'značka' if mark_before else 'slovo'})")
            else:
                plain += 1
                plain_after_mark += mark_before
    print(f"slov s ee: {with_run}, z toho hned po značce (nebo po čáře) {after_mark}; ostatních slov {plain}, z toho po značce {plain_after_mark}\n")


def quarters(wheel) -> None:
    print("## 3 slova s e a slova s a v prstencích 1 a 3 po čtvrtinách (kopie řady nad středem slova)")
    for quarter in range(4):
        found = [item.text for name in telo.RING_WORDS for item in words_of(wheel, name) if quarter_of(item.middle) == quarter]
        print(f"   {quarter + 1}. čtvrtina: {len(found)} slov, s e {sum('e' in text for text in found)}, s a {sum('a' in text for text in found)}: {' '.join(found)}")
    print()


def halves(wheel) -> None:
    print("## 4 f nebo p položky proti půlce řady nad ní (1. a 2. kopie píšou f, 3. a 4. p)")
    fits = total = 0
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in wheel.standing(name):
            signs = [glyph for glyph in telo.glyphs(item.text) if glyph in ("f", "p", "cfh", "cph")]
            for glyph in signs:
                wanted = "f" if quarter_of(item.middle) < 2 else "p"
                fit = glyph.replace("c", "").replace("h", "") == wanted
                fits += fit
                total += 1
                print(f"   {virtual.SAID[name]} {item.text:<10} {item.middle:5.0f}° {quarter_of(item.middle) + 1}. kopie: {glyph} {'sedí' if fit else 'nesedí'}")
    print(f"sedí {fits} z {total} (prstence 1, 3 a 4; střed zvlášť níž)\n")


def centre() -> None:
    print("## 5 vysoký znak nápisů středu")
    for text, heading in virtual.SPOKES.items():
        quarter = quarter_of(heading)
        print(f"   paprskem  {text:<14} míří na {heading:5.1f}° ({quarter + 1}. kopie, řada tam píše {'f' if quarter < 2 else 'p'}): vysoké znaky {' '.join(telo.gallows_of(telo.glyphs(text.replace(' ', '')))) or '-'}; smyček {telo.loops_of(telo.glyphs(text.replace(' ', '')))}")
    for text, start, end, _ in drawing.ALONG:
        read = reading.CENTRE.get(text, text)
        print(f"   obloukem  {read:<14} {start:5.1f}° až {end:5.1f}°: vysoké znaky {' '.join(telo.gallows_of(telo.glyphs(read))) or '-'}; smyček {telo.loops_of(telo.glyphs(read))}")
    print()


def clothes(wheel) -> None:
    print("## 6 vysoký znak před lavicí a lavice s pírkem na prstencích")
    before_bench = []
    starts_bench = []
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in words_of(wheel, name):
            word = telo.glyphs(item.text)
            for place in range(len(word) - 1):
                if word[place] in telo.GALLOWS and word[place + 1] in telo.BENCHES:
                    before_bench.append((item.text, word[place]))
            if word[0] in telo.BENCHES:
                starts_bench.append(item.text)
    print(f"   vysoký znak hned před lavicí: {before_bench}; p nebo f {sum(1 for _, glyph in before_bench if glyph in 'pf')} z {len(before_bench)}")
    print(f"   slovo začíná lavicí: {starts_bench}; sh {sum(1 for text in starts_bench if text.startswith('sh'))} z {len(starts_bench)}\n")


def rays_of_171(wheel) -> None:
    print("## 7 vysoký znak na paprscích čtyř 171 řady: první prstenec a třetí prstenec při natočení vnitřního kotouče")
    rays = [item.middle for item in wheel.standing(virtual.ROW) if item.text == "171"]
    for turn in (0.0, 64.0, 156.8, 157.1):
        turned = wheel.copy()
        turned.turn("prstenec3", turn)
        print(f"   vnitřní kotouč o {turn}°")
        for ray in rays:
            above = [item for item in turned.standing("prstenec1") if item.covers(ray) or virtual.apart(item.middle, ray) <= 1.5]
            below = [item for item in turned.standing("prstenec3") if item.covers(ray) or virtual.apart(item.middle, ray) <= 1.5]
            print(f"      paprsek {ray:5.1f}°: 1. prstenec {' '.join(item.text for item in above) or '·':<10} ({' '.join(''.join(telo.gallows_of(telo.glyphs(item.text))) for item in above) or '-'}) | 3. prstenec {' '.join(item.text for item in below) or '·':<10} ({' '.join(''.join(telo.gallows_of(telo.glyphs(item.text))) for item in below) or '-'})")
    print()


def stepped(text: list[list[int]]) -> dict[str, int]:
    down = sum(1 for counts in text for before, after in zip(counts, counts[1:]) if after == before - 1)
    up = sum(1 for counts in text for before, after in zip(counts, counts[1:]) if after == before + 1)
    stay = sum(1 for counts in text for before, after in zip(counts, counts[1:]) if after == before)
    pairs = sum(len(counts) - 1 for counts in text if counts)
    after_none = [after for counts in text for before, after in zip(counts, counts[1:]) if before == 0]
    descents = sum(1 for counts in text for start in range(len(counts) - 3) if tuple(counts[start : start + 4]) == DESCENT)
    return {"dvojic": pairs, "o jeden dolů": down, "o jeden nahoru": up, "beze změny": stay, "zůstane nebo o jeden dolů": down + stay, "po slově bez obloučku": len(after_none), "z toho tři a víc": sum(1 for value in after_none if value >= 3), "řad 3 2 1 0": descents}


def steps_in_text() -> None:
    print("## 8 kroky počtu obloučků mezi sousedními slovy řádku, po rukách (lavice 2)")
    rng = random.Random(SEED)
    for said, layers in FORMS:
        for hand in HANDS:
            text = [[telo.arcs(word) for word in line] for line in corpus.lines(layers, hands=hand)]
            real = stepped(text)
            dealt = {name: 0.0 for name in real}
            for _ in range(SHUFFLES):
                shuffled = [rng.sample(counts, len(counts)) for counts in text]
                for name, value in stepped(shuffled).items():
                    dealt[name] += value / SHUFFLES
            pairs = real["dvojic"]
            print(f"   {said}, ruka {hand}: dvojic {pairs}; o jeden dolů {real['o jeden dolů']} (přeházené {dealt['o jeden dolů']:.0f}), o jeden nahoru {real['o jeden nahoru']} ({dealt['o jeden nahoru']:.0f}); zůstane nebo o jeden dolů {100 * real['zůstane nebo o jeden dolů'] / pairs:.1f} % ({100 * dealt['zůstane nebo o jeden dolů'] / pairs:.1f} %); po slově bez obloučku tři a víc {real['z toho tři a víc']} z {real['po slově bez obloučku']} = {100 * real['z toho tři a víc'] / max(1, real['po slově bez obloučku']):.1f} % ({100 * dealt['z toho tři a víc'] / max(1.0, dealt['po slově bez obloučku']):.1f} %); řad 3 2 1 0: {real['řad 3 2 1 0']} ({dealt['řad 3 2 1 0']:.1f})")
        print()


def steps_in_circles() -> None:
    print("## 9 tytéž kroky v textech psaných do kruhu (lokusy C) mimo f57v")
    lines = telo.raw_lines(joined=False)
    text = [[telo.arcs(word) for word in words] for locus, (page, kind, _, words, _) in lines.items() if kind.startswith("C") and page != "f57v" and len(words) > 1]
    real = stepped(text)
    print(f"   textů {len(text)}, dvojic {real['dvojic']}: o jeden dolů {real['o jeden dolů']}, o jeden nahoru {real['o jeden nahoru']}, beze změny {real['beze změny']}, řad 3 2 1 0 {real['řad 3 2 1 0']}")
    for kinds in ("C", "R", "CR"):
        text = [[telo.arcs(word) for word in words] for locus, (page, kind, _, words, _) in lines.items() if kind[0] in kinds and page != "f57v" and len(words) > 1]
        real = stepped(text)
        print(f"   lokusy {kinds}: textů {len(text)}, dvojic {real['dvojic']}: dolů {real['o jeden dolů']}, nahoru {real['o jeden nahoru']}")


if __name__ == "__main__":
    main()
