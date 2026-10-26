"""
Atlas of the wheel of f57v: for every word, where on the wheel to take which pieces to write it, fewest pieces
first (RemoteFox 26 Oct 2026, 04:25: "take different words of the manuscript, things from 66, and just look at
the wheel: where do I have to take which things to get these words ... they can be variants, half a word here, or
this is not there, I have to put it together from letters"). An atlas to read, not a measure.

Question  For each word: which decompositions into pieces of the wheel's items have the fewest pieces, where does
          every piece stand (ring, item, angle, part of the item), and how do the pieces of one decomposition lie
          to each other on the wheel (same item, neighbours, same ray, degrees and places of the row apart).
Measure   None. The count of pieces orders the decompositions; nothing is scored against a null (RemoteFox: no
          statistics, an atlas). That a word can be composed says nothing by itself: every sign stands on the
          wheel five times and more (canon, point 5); what a reader can use is where the pieces lie.
Null      None by design.
Control   tests/test_wheel_atlas.py on words decomposed by hand (`daiin` a whole item of ring 3, `qokal` = `q` from
          `qokar` + the whole item `okal`, `chedy` = the start of `chedaiin` + `y`, a reversed piece, a sign the
          wheel lacks, the relations between pieces).

Pieces    A piece is a run of units of one reading of one item: the whole item, its start, its end, a run inside
          it, or one unit (a mark or a sign of the row of seventeen, else one unit inside an item); a part of a
          mark or of a sign of the row (`ee` of the mark `sh` read `see`) counts as a single letter, and so does
          every piece of a mark or of the row. Items: rings
          1 to 4 as RemoteFox reads them (f57v_reading.joined over data/f57v_prstence.tsv: `saly`, `dydas`,
          `saiin`, the sixteenth place `e`, `m` not `g`, `sh` for `ch'`), the eight inscriptions of the centre
          (`ocfhor okear` as two words, `aralarar` for `ara?arar`) and `dairal` outside the circle. A piece never
          spans two items. Forward only by default; pieces read backwards are a separate run, reported when they
          give fewer pieces. Moves of kolo_navod_tahy_navrh.md covered: T1 whole item, T2 part of an item, T3 one
          sign, T7 a substring of the centre; not covered: frames from a pair of marks (T4), the count of e as a
          parameter (T5), what stands under what after a turn (T6), swaps from a pair (T8), v as a variable (T9),
          q made by a rule (T10).
Alphabet  Word and item go through canon_alphabet.unit_readings, every reading an alternative per occurrence: ch =
          e e, a bench gallows = the gallows with its two e in the orders tee / ete / eet, sh = the bench with s,
          r or d (nine readings), the a family one unit as written (aiin, ar, al ...), k and t apart, f and p
          apart, bare c before a gallows the begun bench. A word takes the reading the wheel composes with the
          fewest pieces and the atlas says which one it took; so does an item with alternatives (`shkeal`). r and
          s are kept apart (canon, point 6); the r/s hook (rs_hook) is a separate run, reported when it gives
          fewer pieces. Nothing else is merged.
Order     Among decompositions with the same number of pieces: fewer missing signs, fewer single letters, more
          whole items, more pieces from an edge of an item (start or end) than from inside, forward before
          backwards. Among the places that give the same piece the best part comes first, then the one nearest by
          angle to the place of the piece before it (said as "z N míst"), then ring and number.
Geometry  For every place of a piece: ring, number of the item along its ring (clockwise from the drawn start,
          counted over the items as RemoteFox reads them: ring 1 has 51, `saly` is item 2; ring 4 starts with `o` at
          298.85 degrees as the table has it, the analysis starts it at the `v` after it), angle, quarter of the row of seventeen (boundaries in the gaps
          between its copies), degrees after the start of the first quarter, the sign of the row nearest by
          angle (place 1 to 17 and quarter), the item before and after on the same ring, the items on the same
          ray one ring out and one ring in, the nearest run of marks before and after on the same ring, the
          nearest v (beak; all fourteen are drawn the same way, point outwards: remotefox_analyza_spojeni_dokumentu,
          pokus 8, so only the place is known, not a direction) and the nearest head of the four figures of the
          centre (f57v_drawing.FIGURES). The hands of the figures are read only as which quarter points to which
          (remotefox_analyza_kola, "Ruce postav"), with no angles: not used.

Words     f66r in RemoteFox's reading (remotefox/cteni/f66r.txt through page_readings): the column of fifteen words,
          the thirty-two lines of text and the label under the drawing; the column of thirty-four single signs is
          left out (each is one sign of the wheel). Every alternative of his ({r|s}, {o|a} ...) is a variant of the
          word; two words across an uncertain space (",") are also tried joined. The 200 commonest words of the whole
          book: corpus.tokens() with corpus.use_reading("remotefox") (his reading where he has read the page, f49v
          and f66r, ZL elsewhere), every locus kind, words with an unreadable glyph left out.

Output    data/wheel_atlas_run.txt (every word: up to five decompositions with the fewest pieces with their count,
          the best without single letters, backwards and r/s when shorter), data/wheel_atlas_f66r.md and
          data/wheel_atlas_top200.md (a summary, a table word | pieces | decomposition | note, and the geometry of
          every piece of the best decomposition), data/wheel_atlas_paths.jsonl for a program: one record per item
          (all of its geometry), per piece string (every place that gives it) and per path (the decompositions
          with the fewest pieces and one more, at most PATHS_KEPT per word and run, with the relations between
          consecutive pieces). relation() computes the relation of any two places.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_atlas.py > wheel_atlas_run.txt
"""

from __future__ import annotations

import csv
import json
import corpus
import itertools
import page_readings
import canon_alphabet as canon
import f57v_drawing as drawing
from pathlib import Path
from f57v_reading import RED
from dataclasses import field
from f57v_reading import CENTRE
from f57v_reading import joined
from collections import Counter
from f57v_reading import doubted
from dataclasses import dataclass

RING_TABLE = Path("f57v_prstence.tsv")
RINGS = ("1", "2", "3", "4")
RING_ORDER = ("vně", "1", "2", "3", "4", "střed")
ROW_LENGTH = 17
TOP = 200
SHOWN = 5
PATHS_KEPT = 40
ENUMERATED = 20000
F66R_WORD_COLUMN = range(1, 16)
F66R_SIGN_COLUMN = range(16, 50)
F66R_BLOCKS = (2, 2, 3, 2, 2, 2, 2, 3, 2, 3, 3, 2, 2, 2, 2)
OUT_RUN = "wheel_atlas_run.txt"
OUT_MD = {"f66r": Path("wheel_atlas_f66r.md"), "top200": Path("wheel_atlas_top200.md")}
OUT_JSONL = Path("wheel_atlas_paths.jsonl")
KIND_RANK = {"whole": 0, "start": 1, "end": 1, "inner": 2}
KIND_CZ = {"whole": "celá", "start": "začátek", "end": "konec", "inner": "uvnitř"}
FORWARD = "forward"
BACKWARD = "backward"
NO_LETTERS = "no_letters"
RS_HOOK = "rs_hook"

Units = tuple[str, ...]
Cost = tuple[int, int, int, int, int, int]
ZERO: Cost = (0, 0, 0, 0, 0, 0)
GAP_COST: Cost = (1, 1, 1, 1, 1, 0)


def main() -> None:
    wheel = load_wheel()
    index = PieceIndex(wheel)
    words = {"f66r": f66r_words(), "top200": top_words()}
    records: list[dict] = [{**item.record(), **{k: v for k, v in wheel.geometry(item).items() if not k.endswith("_text")}} for item in wheel.items]
    used_pieces: set[Units] = set()
    print(f"wheel: {len(wheel.items)} items ({', '.join(f'{ring} {n}' for ring, n in Counter(i.ring for i in wheel.items).items())}); piece strings forward {index.size(False)}, with backwards {index.size(True)}")
    print(f"words: f66r {len(words['f66r'])} distinct (RemoteFox's reading, remotefox/cteni/f66r.txt), top {TOP} of the book ({corpus.READING} reading through corpus.py)")
    for source, found in words.items():
        atlases = [atlas_of(word, index) for word in found]
        print_run(source, atlases)
        OUT_MD[source].write_text(markdown(source, atlases, wheel), encoding="utf-8")
        for atlas in atlases:
            records.extend(atlas.records(source, wheel))
            used_pieces.update(piece for run in atlas.runs.values() for path in run.kept for piece in path.pieces)
    records.extend({"type": "piece", "units": render(piece), "places": [place.record() for place in index.places(piece, True)]} for piece in sorted(used_pieces) if piece in index)
    with OUT_JSONL.open("w", encoding="utf-8") as out:
        for record in records:
            out.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"\nwritten: {OUT_MD['f66r']}, {OUT_MD['top200']}, {OUT_JSONL} ({len(records)} records)")


def load_wheel() -> Wheel:
    """The items of the four rings in RemoteFox's reading, the centre and the word outside, with their geometry."""
    with RING_TABLE.open(encoding="utf-8") as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    raw = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == ring] for ring in RINGS}
    read = joined(raw)
    items: list[Item] = []
    for ring in RINGS:
        name = f"prstenec{ring}"
        for number, (text, start, end) in enumerate(read[name], 1):
            mark = ring != "2" and ((name, text) in RED or len(canon.GLYPHS.findall(text)) == 1)
            items.append(Item(ring, number, text, start, end, mark, doubted(name, (text, start, end))))
    centre = [(text, start, end) for text, start, end, _ in drawing.ALONG] + [(text, angle, angle) for text, angle, *_ in drawing.RAYS]
    for number, (text, start, end) in enumerate(sorted(centre, key=lambda c: c[1]), 1):
        for part in CENTRE.get(text, text).split():
            items.append(Item("střed", number, part, start, end, False, False))
    items.append(Item("vně", 1, drawing.OUTSIDE[0], drawing.OUTSIDE[1], drawing.OUTSIDE[1], False, False))
    return Wheel(items)


def f66r_words() -> list[Word]:
    """
    The words of f66r in RemoteFox's reading: the column of words, the text and the label (the column of single
    signs left out), every alternative a variant, neighbours across an uncertain space also joined.
    """
    lines = page_readings.load("f66r", "remotefox")
    column = [line for line in lines if int(line.number) in F66R_SIGN_COLUMN]
    if len(column) != len(F66R_SIGN_COLUMN) or any(len(line.words) != 1 for line in column):
        raise ValueError("f66r: the column of single signs is not the 34 loci f66r.16 to f66r.49 of one sign each")

    blocks = signs_under_words([line.words[0].eva.replace("@", "").replace(";", "") for line in column])
    found: dict[tuple[str, ...], Word] = {}
    for line in lines:
        if int(line.number) in F66R_SIGN_COLUMN:
            continue
        if int(line.number) in F66R_WORD_COLUMN:
            read = line.words[0]
            add_word(found, read.variants, read.written, line.locus, "")
            found[read.variants].block = blocks[int(line.number) - F66R_WORD_COLUMN.start]
            continue
        for k, read in enumerate(line.words):
            add_word(found, read.variants, read.written, line.locus, "")
            if line.spaces[k + 1] == ",":
                after = line.words[k + 1]
                variants = tuple(dict.fromkeys(a + b for a in read.variants for b in after.variants))
                add_word(found, variants, f"{read.written},{after.written}", line.locus, "joined across an uncertain space")
    return list(found.values())


def signs_under_words(signs: list[str]) -> list[str]:
    """
    The signs of the column that stand under each word of the column of words (remotefox_f66r_alt_prepis.md,
    "Levé sloupce": two under every word, three under qor, fary, ykaly and doly).
    """
    if sum(F66R_BLOCKS) != len(signs):
        raise ValueError(f"f66r: {len(signs)} signs in the column, the blocks hold {sum(F66R_BLOCKS)}")
    cuts = list(itertools.accumulate(F66R_BLOCKS, initial=0))
    return [" ".join(signs[a:b]) for a, b in itertools.pairwise(cuts)]


def add_word(found: dict[tuple[str, ...], Word], variants: tuple[str, ...], written: str, locus: str, note: str) -> None:
    word = found.setdefault(variants, Word(variants[0], variants, written, note))
    word.count += 1
    word.loci.append(locus)


def top_words() -> list[Word]:
    """The TOP commonest written words of the whole book, RemoteFox's reading where he has read the page."""
    corpus.use_reading("remotefox")
    counts = Counter(token.written for token in corpus.tokens() if token.noise != "unreadable")
    top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:TOP]
    out = []
    for written, count in top:
        word = Word(written, (written,), written, "")
        word.count = count
        out.append(word)
    return out


def atlas_of(word: Word, index: PieceIndex) -> Atlas:
    """Every run of the atlas for one word: forward, without single letters, with backwards, with the r/s hook."""
    readings = word_readings(word.variants, rs_hook=False)
    runs = {
        FORWARD: decompose(readings, index, backward=False, letters=True),
        NO_LETTERS: decompose(readings, index, backward=False, letters=False),
        BACKWARD: decompose(readings, index, backward=True, letters=True),
        RS_HOOK: decompose(word_readings(word.variants, rs_hook=True), index, backward=False, letters=True),
    }
    return Atlas(word, runs)


def word_readings(variants: tuple[str, ...], rs_hook: bool) -> list[Reading]:
    """Every reading of every variant of a word in the units of the canon, with what each reading chose."""
    out: dict[Units, Reading] = {}
    for variant in variants:
        for units, notes in expand(variant, rs_hook):
            out.setdefault(units, Reading(variant, units, notes))
    return list(out.values())


def expand(written: str, rs_hook: bool = False) -> list[tuple[Units, tuple[str, ...]]]:
    """
    The readings of a word as written (EVA) as flat runs of units, each with a note per unit of the written word
    that had alternatives ("sh→ese", "ckh→kee", "r→s").
    """
    positions = canon.unit_readings(written, rs_hook=rs_hook)
    labels = written_units(written)
    if len(labels) != len(positions):
        raise ValueError(f"{written!r}: {len(labels)} written units against {len(positions)} positions of the canon")

    out = []
    for choice in itertools.product(*positions):
        units = tuple(unit for alternative in choice for unit in alternative)
        notes = tuple(f"{label}→{render(alternative)}" for label, alternative, alternatives in zip(labels, choice, positions) if len(alternatives) > 1)
        out.append((units, notes))
    return out


def written_units(written: str) -> list[str]:
    """The written units one per position of canon.unit_readings (a bare c and the gallows after it are one)."""
    units = canon.UNIT.findall(written)
    out, i = [], 0
    while i < len(units):
        if units[i] == "c" and i + 1 < len(units) and units[i + 1] in canon.GALLOWS:
            out.append(units[i] + units[i + 1])
            i += 2
            continue
        out.append(units[i])
        i += 1
    return out


def decompose(readings: list[Reading], index: PieceIndex, backward: bool, letters: bool) -> Run:
    """
    The decompositions of a word over all its readings with the fewest pieces (missing signs first) and with one
    piece more: their exact counts, the PATHS_KEPT best of them (at most ENUMERATED looked at), best first.
    """
    tables = [PathTable(reading, index, backward, letters) for reading in readings]
    feasible = [table for table in tables if table.reachable]
    if not feasible:
        return Run(None, [], 0, 0, False)

    best = min(table.least for table in feasible)
    counts = [sum(table.count(best[0], best[1] + extra) for table in feasible if table.least[0] == best[0]) for extra in (0, 1)]
    paths: list[Path_] = []
    for table in feasible:
        if table.least[0] == best[0]:
            paths.extend(table.paths(best[0], best[1] + 1, ENUMERATED - len(paths)))
        if len(paths) >= ENUMERATED:
            break
    paths.sort(key=lambda p: (p.gaps, len(p.pieces), p.cost, p.reading.notes, p.bounds))
    for path in paths[:PATHS_KEPT]:
        path.choose_places(index, backward)
    return Run(best, paths[:PATHS_KEPT], counts[0], counts[1], len(paths) >= ENUMERATED)


def print_run(source: str, atlases: list[Atlas]) -> None:
    print("\n" + "=" * 110)
    print(f"{source}: {len(atlases)} words")
    for atlas in atlases:
        word = atlas.word
        forward = atlas.runs[FORWARD]
        print(f"\n{word.eva}  ({word.count}x{', ' + ' '.join(word.loci[:4]) if source == 'f66r' else ''}{', written ' + word.written if word.written != word.eva else ''}{', ' + word.note if word.note else ''})")
        if forward.best is None:
            print("   no decomposition")
            continue
        print(f"   fewest pieces {forward.best[1]} (missing signs {forward.best[0]}): {forward.exact} decompositions{' (enumeration capped)' if forward.capped else ''}, with one piece more {forward.exact_more}")
        minimal = [path for path in forward.kept if len(path.pieces) == forward.best[1]]
        for k, path in enumerate(minimal[:SHOWN], 1):
            print(f"   {k}. {path.text()}")
        no_letters = atlas.runs[NO_LETTERS]
        print(f"   without single letters: {no_letters.kept[0].text() if no_letters.kept else 'none'}")
        for name, label in ((BACKWARD, "with backwards"), (RS_HOOK, "with r/s as either")):
            run = atlas.runs[name]
            if run.best is not None and run.best < forward.best:
                print(f"   {label}: {run.best[1]} pieces: {run.kept[0].text()}")


def markdown(source: str, atlases: list[Atlas], wheel: Wheel) -> str:
    """The readable page: summary, the table of words, the geometry of every piece of the best decomposition."""
    title = {"f66r": "f66r v čtení RemoteFoxe", "top200": f"{TOP} nejčastějších slov knihy"}[source]
    origin = {
        "f66r": "Text: `remotefox/cteni/f66r.txt` (čtení RemoteFoxe ze skenu, ne ZL), sloupec slov, 32 řádků textu a popisek pod kresbou; sloupec 34 samostatných znaků vynechaný (každý je jeden znak kola). Jeho alternativy (`{r|s}`, `{o|a}` …) jsou varianty slova; dvě slova přes nejistou mezeru (`,`) jsou zkoušená i spojená.",
        "top200": f"Text: celá kniha přes `corpus.py` (`use_reading(\"remotefox\")`: f49v a f66r v čtení RemoteFoxe, jinde ZL), všechny druhy lokusů, slova s nečitelným znakem vynechaná; {TOP} nejčastějších zapsaných tvarů.",
    }[source]
    lines = [f"# Atlas kola: {title}", "", "Každé slovo složené z kusů kola f57v, od nejmenšího počtu kusů. Kus je celá položka prstence, její začátek nebo konec, kus uvnitř položky, nebo jeden znak (značka nebo znak řady sedmnácti). Žádná statistika, žádná nula: atlas na čtení. Skript `scripts/wheel_atlas.py`, plný výpis `data/wheel_atlas_run.txt` (až pět rozkladů na slovo a jejich počet), pro program `data/wheel_atlas_paths.jsonl`.", "", origin, "", "Abeceda kola podle kanonu, čtení po výskytu: `ch` = `ee`, lavice s vysokým znakem `kee` / `eke` / `eek`, `sh` = lavice se `s`, `r` nebo `d` (9 čtení), rodina `a` jeden znak (`aiin`, `ar`, `al` …), `k` ≠ `t`, `f` ≠ `p`, `r` ≠ `s`. Slovo bere čtení, které kolo složí nejmíň kusy; které to bylo, je v poznámce. Kusy jen dopředu; pozpátku a `r`/`s` prohozené zvlášť v poznámce, když dají míň kusů.", ""]
    lines += summary(atlases)
    lines += ["", "## Slova", "", "Kus ← prstenec #položka (úhel) `text položky` [která část]. P1 až P4 = prstence zvenku dovnitř (P2 = řada sedmnácti), S = nápis středu, V = `dairal` vně kola. Rozklad v tabulce je první z rozkladů s nejmenším počtem kusů (pořadí: míň jednotlivých písmen, víc celých položek, víc kusů od kraje položky).", "", "| slovo | kusů | rozklad | poznámka |", "|---|---|---|---|"]
    for atlas in atlases:
        lines.append(table_row(atlas))
    lines += ["", "## Geometrie kusů", "", "Ke každému kusu prvního rozkladu: kde položka leží a co je kolem ní. ¼ = čtvrtina řady (hranice v mezerách mezi kopiemi řady), od čáry = stupňů po směru hodin od začátku první čtvrtiny, řada = nejbližší znak řady sedmnácti (místo/čtvrtina), před / za = sousední položky téhož prstence, ven / dovnitř = položka na tomtéž paprsku o prstenec dál od středu / blíž ke středu (– = mezera), značky = nejbližší skupina značek před a za na tomtéž prstenci, zobáček = nejbližší `v`, vztah = jak kus leží proti kusu před ním (Δ° po směru hodin, Δ míst řady).", ""]
    for atlas in atlases:
        lines += geometry_block(atlas, wheel)
    return "\n".join(lines) + "\n"


def summary(atlases: list[Atlas]) -> list[str]:
    groups: dict[str, list[str]] = {name: [] for name in CATEGORIES}
    for atlas in atlases:
        groups[atlas.category()].append(f"`{atlas.word.eva}`")
    lines = ["## Souhrn", ""]
    for name, label in CATEGORIES.items():
        if groups[name]:
            lines.append(f"- **{label}** ({len(groups[name])}): {', '.join(groups[name])}")
    shorter_back = [f"`{a.word.eva}`" for a in atlases if a.shorter(BACKWARD)]
    shorter_rs = [f"`{a.word.eva}`" for a in atlases if a.shorter(RS_HOOK)]
    lines.append(f"- **Pozpátku míň kusů** ({len(shorter_back)}): {', '.join(shorter_back) or 'žádné'}")
    lines.append(f"- **S `r`/`s` prohozeným míň kusů** ({len(shorter_rs)}): {', '.join(shorter_rs) or 'žádné'}")
    lines += ["", "**Položky, které se opakují napříč slovy** (kusy aspoň o dvou jednotkách v prvním rozkladu každého slova; kolik slov položku bere a která):", ""]
    users: dict[str, list[str]] = {}
    labels: dict[str, str] = {}
    for atlas in atlases:
        path = atlas.first()
        if path is None:
            continue
        for piece, place in zip(path.pieces, path.chosen):
            if place is None or len(piece) < 2:
                continue
            users.setdefault(place.item.id, [])
            if f"`{atlas.word.eva}`" not in users[place.item.id]:
                users[place.item.id].append(f"`{atlas.word.eva}`")
            labels[place.item.id] = place.item.label()
    ranked = sorted(users.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    for item_id, found in ranked:
        if len(found) < 2:
            break
        shown = ", ".join(found[:25]) + (f" … (+{len(found) - 25})" if len(found) > 25 else "")
        lines.append(f"- {labels[item_id]}: {len(found)} slov: {shown}")
    return lines


def table_row(atlas: Atlas) -> str:
    word = atlas.word
    forward = atlas.runs[FORWARD]
    path = atlas.first()
    if path is None:
        return f"| `{word.eva}` | – | nejde složit | |"

    notes = []
    if word.written != word.eva:
        notes.append(f"zapsáno `{word.written}`")
    if word.note:
        notes.append("spojeno přes nejistou mezeru")
    if word.block:
        notes.append(f"sloupec slov, pod ním znaky `{word.block}`")
    notes.append(f"{word.count}×")
    if path.reading.notes:
        notes.append("čtení " + ", ".join(f"`{n}`" for n in path.reading.notes))
    if path.reading.variant != word.eva:
        notes.append(f"varianta `{path.reading.variant}`")
    notes.append(f"rozkladů s nejmenším počtem kusů: {forward.exact}")
    if path.letters:
        no_letters = atlas.runs[NO_LETTERS]
        notes.append(f"bez písmen: {len(no_letters.kept[0].pieces)} kusů ({no_letters.kept[0].text(md=True)})" if no_letters.kept else "bez písmen nejde")
    for name, label in ((BACKWARD, "pozpátku"), (RS_HOOK, "s `r`↔`s`")):
        if atlas.shorter(name):
            notes.append(f"{label}: {atlas.runs[name].best[1]} kusů ({atlas.runs[name].kept[0].text(md=True)})")
    if any(place is not None and place.item.doubted for place in path.chosen):
        notes.append("bere `r?` (nejisté místo 12 řady nebo P4 104°)")
    return f"| `{word.eva}` | {len(path.pieces)} | {path.text(md=True)} | {'; '.join(notes)} |"


def geometry_block(atlas: Atlas, wheel: Wheel) -> list[str]:
    path = atlas.first()
    if path is None:
        return []

    lines = [f"### `{atlas.word.eva}`", "", "| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    previous: Place | None = None
    for piece, place, others in zip(path.pieces, path.chosen, path.alternatives):
        if place is None:
            lines.append(f"| `{render(piece)}` | není na kole | | | | | | | | | |")
            previous = None
            continue
        item = place.item
        geo = wheel.geometry(item)
        relation_text = describe_relation(relation(previous, place, wheel)) if previous is not None else ""
        source = item.label() + (f" ({others} míst)" if others > 1 else "")
        lines.append(
            f"| `{render(piece)}` | {source} | {place.part_cz()} | {fmt_angle(item.start)}–{fmt_angle(item.end)} | {geo['quarter']} / {fmt_angle(geo['from_start'])} | {geo['row_text']} | {geo['prev_text']} / {geo['next_text']} | {geo['out_text']} / {geo['in_text']} | {geo['marks_before_text']} / {geo['marks_after_text']} | {geo['beak_text']} | {relation_text} |"
        )
        previous = place
    lines.append("")
    return lines


def relation(a: Place, b: Place, wheel: Wheel) -> dict:
    """How place b lies against place a: same item, same ring and items apart, degrees and places of the row apart, same ray."""
    x, y = a.item, b.item
    out = {"same_item": x is y, "same_ring": x.ring == y.ring, "delta_degrees": round(clockwise(x.mid, y.mid), 2), "same_ray": overlapping(x, y) and x.ring != y.ring}
    out["delta_items"] = None
    if x.ring == y.ring and x.ring in RINGS:
        n = wheel.ring_size(x.ring)
        delta = (y.number - x.number) % n
        out["delta_items"] = delta - n if delta > n // 2 else delta
    rx, ry = wheel.row_index(x.mid), wheel.row_index(y.mid)
    delta_row = (ry - rx) % (4 * ROW_LENGTH)
    out["delta_row_places"] = delta_row - 4 * ROW_LENGTH if delta_row > 2 * ROW_LENGTH else delta_row
    out["same_row_place"] = (rx - ry) % ROW_LENGTH == 0
    return out


def describe_relation(rel: dict) -> str:
    if rel["same_item"]:
        return "stejná položka"
    parts = []
    if rel["delta_items"] is not None:
        parts.append("sousední položka" if abs(rel["delta_items"]) == 1 else f"o {rel['delta_items']:+d} položek")
    else:
        parts.append("jiný prstenec")
    if rel["same_ray"]:
        parts.append("stejný paprsek")
    parts.append(f"{fmt_signed(rel['delta_degrees'])}°")
    parts.append(f"{rel['delta_row_places']:+d} míst řady")
    if rel["same_row_place"] and rel["delta_row_places"] != 0:
        parts.append("stejné místo řady v jiné čtvrtině")
    return ", ".join(parts)


def clockwise(a: float, b: float) -> float:
    """Degrees from a to b clockwise, in (-180, 180]."""
    d = (b - a) % 360
    return d - 360 if d > 180 else d


def overlapping(x: Item, y: Item) -> bool:
    """Whether the angular spans of two items overlap (a single angle counts as a span of zero)."""
    return x.covers(y.mid) or y.covers(x.mid) or x.covers(y.start) or x.covers(y.end)


def render(units: Units) -> str:
    return "".join(f"({ord(u[0]) - canon.PRIVATE_USE})" if len(u) == 1 and ord(u[0]) >= canon.PRIVATE_USE else u for u in units)


def fmt_angle(angle: float) -> str:
    return f"{angle:.1f}°".replace(".", ",")


def fmt_signed(value: float) -> str:
    return f"{value:+.1f}".replace(".", ",")


CATEGORIES = {
    "whole": "Celou položkou kola",
    "one_piece": "Jedním kusem položky (začátek, konec nebo vnitřek)",
    "halves": "Z půlek a celých položek, bez jednotlivých písmen",
    "mixed": "Kusy i jednotlivá písmena",
    "letters": "Jen z jednotlivých písmen",
    "missing": "Se znakem, který na kole není",
}


@dataclass
class Item:
    """One item of the wheel: ring, number along the ring, text in RemoteFox's reading, angles, its readings in units."""

    ring: str
    number: int
    text: str
    start: float
    end: float
    mark: bool
    doubted: bool
    readings: list[tuple[Units, tuple[str, ...]]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.readings = expand(self.text)

    @property
    def id(self) -> str:
        if self.ring in RINGS:
            return f"P{self.ring}#{self.number}"
        return f"S{self.number}:{self.text}" if self.ring == "střed" else "V:dairal"

    @property
    def span(self) -> float:
        return (self.end - self.start) % 360

    @property
    def mid(self) -> float:
        return (self.start + self.span / 2) % 360

    def covers(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= self.span

    def shown_text(self) -> str:
        return self.text.replace("@", "").replace(";", "") if self.text.startswith("@") else self.text

    def label(self) -> str:
        prefix = {"střed": "S", "vně": "V"}.get(self.ring, f"P{self.ring}")
        where = f"#{self.number} " if self.ring in RINGS else ""
        extra = ""
        if self.ring == "2":
            extra = f", řada {(self.number - 1) % ROW_LENGTH + 1}/{(self.number - 1) // ROW_LENGTH + 1}"
        return f"{prefix} {where}({fmt_angle(self.start).rstrip('°')}°{extra}) `{self.shown_text()}`"

    def record(self) -> dict:
        return {"type": "item", "id": self.id, "ring": self.ring, "number": self.number, "text": self.text, "start": self.start, "end": self.end, "mid": round(self.mid, 2), "mark": self.mark, "doubted": self.doubted, "readings": [render(units) for units, _ in self.readings]}


@dataclass
class Wheel:
    """The items and their geometry against each other."""

    items: list[Item]

    def __post_init__(self) -> None:
        self.by_ring = {ring: [i for i in self.items if i.ring == ring] for ring in RING_ORDER}
        row = self.by_ring["2"]
        self.start_line = (row[-1].end + clockwise(row[-1].end, row[0].start) / 2) % 360
        self.beaks = [i for i in self.items if i.ring in RINGS and "v" in i.text]
        self._geometry: dict[str, dict] = {}
        for item in self.items:
            self._geometry[item.id] = self.compute_geometry(item)

    def ring_size(self, ring: str) -> int:
        return len(self.by_ring[ring])

    def row_index(self, angle: float) -> int:
        """The place of the row of seventeen nearest by angle, 0 to 67."""
        row = self.by_ring["2"]
        return min(range(len(row)), key=lambda k: abs(clockwise(row[k].mid, angle)))

    def quarter_by_row(self, angle: float) -> int:
        """The quarter of the row whose span (from the gap before its first sign to the gap after its last) holds the angle."""
        row = self.by_ring["2"]
        bounds = []
        for q in range(4):
            first, last = row[q * ROW_LENGTH], row[q * ROW_LENGTH + ROW_LENGTH - 1]
            before = row[q * ROW_LENGTH - 1]
            after = row[(q * ROW_LENGTH + ROW_LENGTH) % len(row)]
            bounds.append(((before.end + clockwise(before.end, first.start) / 2) % 360, (last.end + clockwise(last.end, after.start) / 2) % 360))
        for q, (lo, hi) in enumerate(bounds, 1):
            if (angle - lo) % 360 < (hi - lo) % 360:
                return q
        raise ValueError(f"angle {angle} in no quarter")

    def geometry(self, item: Item) -> dict:
        return self._geometry[item.id]

    def compute_geometry(self, item: Item) -> dict:
        row = self.by_ring["2"]
        r = self.row_index(item.mid)
        sign = row[r]
        geo: dict = {"quarter": self.quarter_by_row(item.mid), "from_start": round((item.mid - self.start_line) % 360, 2)}
        geo["row"] = {"id": sign.id, "place": r % ROW_LENGTH + 1, "quarter": r // ROW_LENGTH + 1, "index": r, "delta": round(clockwise(sign.mid, item.mid), 2)}
        geo["row_text"] = f"`{sign.shown_text()}` {r % ROW_LENGTH + 1}/{r // ROW_LENGTH + 1}"
        ring = self.by_ring[item.ring]
        if item.ring in RINGS:
            k = ring.index(item)
            before, after = ring[k - 1], ring[(k + 1) % len(ring)]
            geo["prev"], geo["next"] = before.id, after.id
            geo["prev_text"], geo["next_text"] = f"`{before.shown_text()}`", f"`{after.shown_text()}`"
        else:
            geo["prev"] = geo["next"] = None
            geo["prev_text"] = geo["next_text"] = "–"
        place = RING_ORDER.index(item.ring)
        for key, other in (("out", place - 1), ("in", place + 1)):
            on_ray = self.on_ray(RING_ORDER[other], item) if 0 <= other < len(RING_ORDER) else []
            geo[key] = [i.id for i in on_ray]
            geo[f"{key}_text"] = " ".join(f"`{i.shown_text()}`" for i in on_ray) or "–"
        geo["marks_before"], geo["marks_after"] = self.marks_around(item)
        geo["marks_before_text"] = self.marks_text(geo["marks_before"], item)
        geo["marks_after_text"] = self.marks_text(geo["marks_after"], item)
        beak = min((b for b in self.beaks if b is not item), key=lambda b: abs(clockwise(item.mid, b.mid)))
        geo["beak"] = {"id": beak.id, "delta": round(clockwise(item.mid, beak.mid), 2)}
        geo["beak_text"] = f"P{beak.ring} `{beak.shown_text()}` {fmt_signed(geo['beak']['delta'])}°"
        head = min(drawing.FIGURES, key=lambda f: abs(clockwise(item.mid, f[0])))[0]
        geo["figure"] = {"angle": head, "delta": round(clockwise(head, item.mid), 2)}
        return geo

    def on_ray(self, ring: str, item: Item) -> list[Item]:
        if ring == "střed":
            return [i for i in self.by_ring[ring] if i.covers(item.mid) or (i.span == 0 and abs(clockwise(i.mid, item.mid)) <= item.span / 2 + 3)]
        if ring == "vně":
            return [i for i in self.by_ring[ring] if item.covers(i.mid)]
        if item.ring == "střed" and item.span == 0:
            return [i for i in self.by_ring[ring] if i.covers(item.mid)]
        return [i for i in self.by_ring[ring] if overlapping(i, item)]

    def marks_around(self, item: Item) -> tuple[list[str], list[str]]:
        """
        The nearest run of marks before and after the item on its ring (rings 1, 3, 4), the item's own run excluded;
        a run does not cross the start of the ring (the drawn line).
        """
        if item.ring not in ("1", "3", "4"):
            return [], []
        ring = self.by_ring[item.ring]
        k = ring.index(item)
        inside = range(len(ring))
        out = []
        for step in (-1, 1):
            j = k + step
            while j in inside and not ring[j].mark:
                j += step
            run = []
            while j in inside and ring[j].mark:
                run.append(ring[j])
                j += step
            out.append([i.id for i in (reversed(run) if step < 0 else run)])
        return out[0], out[1]

    def marks_text(self, ids: list[str], item: Item) -> str:
        if not ids:
            return "–"
        found = [i for i in self.items if i.id in ids]
        delta = clockwise(item.mid, found[len(found) // 2].mid)
        return f"`{' '.join(i.shown_text() for i in found)}` {fmt_signed(delta)}°"


@dataclass(frozen=True)
class Place:
    """One place on the wheel that gives a piece: the item, the reading of the item, the units [start:end], forwards or backwards."""

    item: Item
    reading: int
    start: int
    end: int
    backward: bool

    @property
    def kind(self) -> str:
        n = len(self.item.readings[self.reading][0])
        if self.start == 0 and self.end == n:
            return "whole"
        if self.start == 0:
            return "start"
        return "end" if self.end == n else "inner"

    @property
    def letter(self) -> bool:
        if self.item.mark or self.item.ring == "2":
            return True
        return self.end - self.start == 1 and self.kind != "whole"

    @property
    def cost(self) -> Cost:
        return (0, 1, int(self.letter), int(self.kind != "whole"), int(self.kind == "inner"), int(self.backward))

    def part_cz(self) -> str:
        units = self.item.readings[self.reading][0]
        n = len(units)
        span = f"{self.start + 1}" if self.end - self.start == 1 else f"{self.start + 1}–{self.end}"
        text = KIND_CZ[self.kind] if self.kind == "whole" else f"{KIND_CZ[self.kind]} {span} z {n}"
        if self.backward:
            text = "pozpátku, " + text
        if len(self.item.readings) > 1:
            text += f", položka čtena `{render(units)}`"
        return text

    def short(self) -> str:
        return f"{self.item.label()} [{self.part_cz()}]"

    def record(self) -> dict:
        return {"item": self.item.id, "reading": render(self.item.readings[self.reading][0]), "start": self.start, "end": self.end, "kind": self.kind, "backward": self.backward}


class PieceIndex:
    """Every run of units of every reading of every item, forwards and backwards, to the places that give it."""

    def __init__(self, wheel: Wheel) -> None:
        self.wheel = wheel
        self.forward: dict[Units, list[Place]] = {}
        self.backward: dict[Units, list[Place]] = {}
        for item in wheel.items:
            for r, (units, _) in enumerate(item.readings):
                n = len(units)
                for i in range(n):
                    for j in range(i + 1, n + 1):
                        piece = units[i:j]
                        add_place(self.forward, piece, Place(item, r, i, j, False))
                        if j - i > 1:
                            add_place(self.backward, tuple(reversed(piece)), Place(item, r, i, j, True))
        for found in (*self.forward.values(), *self.backward.values()):
            found.sort(key=lambda p: (p.cost, RING_ORDER.index(p.item.ring), p.item.number))

    def __contains__(self, piece: Units) -> bool:
        return piece in self.forward or piece in self.backward

    def places(self, piece: Units, backward: bool) -> list[Place]:
        out = list(self.forward.get(piece, ()))
        if backward:
            out += self.backward.get(piece, [])
            out.sort(key=lambda p: (p.cost, RING_ORDER.index(p.item.ring), p.item.number))
        return out

    def size(self, backward: bool) -> int:
        return len(set(self.forward) | (set(self.backward) if backward else set()))


def add_place(index: dict[Units, list[Place]], piece: Units, place: Place) -> None:
    found = index.setdefault(piece, [])
    if place not in found:
        found.append(place)


class PathTable:
    """The pieces of one reading of a word (every edge i -> j with its best cost) and the least cost from each position to the end."""

    def __init__(self, reading: Reading, index: PieceIndex, backward: bool, letters: bool) -> None:
        self.reading = reading
        units = reading.units
        n = len(units)
        self.n = n
        self.edges: dict[int, list[tuple[int, Cost]]] = {i: [] for i in range(n)}
        for i in range(n):
            for j in range(i + 1, n + 1):
                places = index.places(units[i:j], backward)
                if not letters:
                    places = [p for p in places if not p.letter]
                if places:
                    self.edges[i].append((j, places[0].cost))
                elif j == i + 1 and letters:
                    self.edges[i].append((j, GAP_COST))
        self.least_from: list[tuple[int, int] | None] = [None] * (n + 1)
        self.least_from[n] = (0, 0)
        for i in range(n - 1, -1, -1):
            options = [(c[0] + self.least_from[j][0], c[1] + self.least_from[j][1]) for j, c in self.edges[i] if self.least_from[j] is not None]
            self.least_from[i] = min(options) if options else None
        self.reachable = self.least_from[0] is not None
        self.least = self.least_from[0]

    def count(self, gaps: int, pieces: int) -> int:
        """The number of decompositions of this reading with exactly these missing signs and pieces."""
        table: list[Counter] = [Counter() for _ in range(self.n + 1)]
        table[self.n][(0, 0)] = 1
        for i in range(self.n - 1, -1, -1):
            for j, cost in self.edges[i]:
                for (g, p), k in table[j].items():
                    if g + cost[0] <= gaps and p + cost[1] <= pieces:
                        table[i][(g + cost[0], p + cost[1])] += k
        return table[0][(gaps, pieces)]

    def paths(self, gaps: int, max_pieces: int, limit: int) -> list[Path_]:
        out: list[Path_] = []
        stack: list[tuple[int, tuple[int, ...], Cost]] = [(0, (0,), ZERO)]
        while stack and len(out) < limit:
            i, bounds, cost = stack.pop()
            if i == self.n:
                out.append(Path_(self.reading, bounds, cost))
                continue
            for j, edge in self.edges[i]:
                rest = self.least_from[j]
                if rest is None:
                    continue
                total = tuple(a + b for a, b in zip(cost, edge))
                if total[0] + rest[0] == gaps and total[1] + rest[1] <= max_pieces:
                    stack.append((j, bounds + (j,), total))
        return out


@dataclass
class Path_:
    """One decomposition: the reading and the cuts, its summed cost, and (after choose_places) the place of every piece."""

    reading: Reading
    bounds: tuple[int, ...]
    cost: Cost
    chosen: list[Place | None] = field(default_factory=list)
    alternatives: list[int] = field(default_factory=list)

    @property
    def pieces(self) -> list[Units]:
        return [self.reading.units[a:b] for a, b in itertools.pairwise(self.bounds)]

    @property
    def gaps(self) -> int:
        return self.cost[0]

    @property
    def letters(self) -> int:
        return self.cost[2]

    def choose_places(self, index: PieceIndex, backward: bool) -> None:
        """The place of every piece: the best part first, then the nearest by angle to the place before it."""
        self.chosen, self.alternatives = [], []
        previous: Place | None = None
        for piece in self.pieces:
            places = index.places(piece, backward)
            if not places:
                self.chosen.append(None)
                self.alternatives.append(0)
                previous = None
                continue
            best = places[0].cost
            tied = [p for p in places if p.cost == best]
            if previous is not None:
                tied.sort(key=lambda p: abs(clockwise(previous.item.mid, p.item.mid)))
            previous = tied[0]
            self.chosen.append(previous)
            self.alternatives.append(len(places))

    def text(self, md: bool = False) -> str:
        parts = []
        for piece, place in zip(self.pieces, self.chosen):
            shown = f"`{render(piece)}`" if md else render(piece)
            parts.append(f"{shown} ← není na kole" if place is None else f"{shown} ← {place.short() if md else plain(place.short())}")
        reading = f" [čtení {', '.join(self.reading.notes)}]" if self.reading.notes and not md else ""
        return " + ".join(parts) + reading

    def record(self, word: Word, source: str, run: str, rank: int, wheel: Wheel) -> dict:
        relations = []
        for k in range(1, len(self.chosen)):
            a, b = self.chosen[k - 1], self.chosen[k]
            if a is not None and b is not None:
                relations.append({"from": k - 1, "to": k, **relation(a, b, wheel)})
        return {
            "type": "path",
            "source": source,
            "word": word.eva,
            "run": run,
            "rank": rank,
            "variant": self.reading.variant,
            "reading": render(self.reading.units),
            "reading_notes": list(self.reading.notes),
            "pieces": [{"units": render(piece), "place": None if place is None else place.record(), "places": n, "letter": place is not None and place.letter} for piece, place, n in zip(self.pieces, self.chosen, self.alternatives)],
            "relations": relations,
        }


def plain(text: str) -> str:
    return text.replace("`", "")


@dataclass
class Reading:
    """One reading of one variant of a word: its units and what it chose where the canon has alternatives."""

    variant: str
    units: Units
    notes: tuple[str, ...]


@dataclass
class Run:
    """The result of one way of decomposing a word: the least (missing signs, pieces), the kept paths, exact counts."""

    best: tuple[int, int] | None
    kept: list[Path_]
    exact: int
    exact_more: int
    capped: bool


@dataclass
class Word:
    """A word to decompose: shown as its main EVA, every variant, as written, how often and where."""

    eva: str
    variants: tuple[str, ...]
    written: str
    note: str
    count: int = 0
    loci: list[str] = field(default_factory=list)
    block: str = ""


@dataclass
class Atlas:
    """All runs of one word."""

    word: Word
    runs: dict[str, Run]

    def first(self) -> Path_ | None:
        kept = self.runs[FORWARD].kept
        return kept[0] if kept else None

    def shorter(self, name: str) -> bool:
        run, forward = self.runs[name], self.runs[FORWARD]
        return run.best is not None and forward.best is not None and run.best < forward.best

    def category(self) -> str:
        path = self.first()
        if path is None or path.gaps:
            return "missing"
        if len(path.pieces) == 1:
            return "whole" if path.chosen[0].kind == "whole" else "one_piece"
        if not path.letters:
            return "halves"
        return "letters" if path.letters == len(path.pieces) else "mixed"

    def records(self, source: str, wheel: Wheel) -> list[dict]:
        out = []
        forward = self.runs[FORWARD]
        out.append({"type": "word", "source": source, "word": self.word.eva, "written": self.word.written, "variants": list(self.word.variants), "count": self.word.count, "loci": self.word.loci, "note": self.word.note, "block": self.word.block, "category": self.category(), "least": forward.best, "decompositions_least": forward.exact, "decompositions_one_more": forward.exact_more, "capped": forward.capped, **{f"least_{name}": self.runs[name].best for name in (NO_LETTERS, BACKWARD, RS_HOOK)}})
        for name, run in self.runs.items():
            if name != FORWARD and not (name == NO_LETTERS or self.shorter(name)):
                continue
            for rank, path in enumerate(run.kept, 1):
                out.append(path.record(self.word, source, name, rank, wheel))
        return out


if __name__ == "__main__":
    main()
