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
          book: box.sources, every kind of locus (book_text; his reading where he has read the page, f49v
          and f66r, ZL elsewhere), every locus kind, words with an unreadable glyph left out.

Output    data/wheel_atlas_run.txt (every word: up to five decompositions with the fewest pieces with their count,
          the best without single letters, backwards and r/s when shorter), data/wheel_atlas_f66r.md and
          data/wheel_atlas_top200.md (a summary, a table word | pieces | decomposition | note, and the geometry of
          every piece of the best decomposition), data/wheel_atlas_paths.jsonl for a program: one record per item
          (all of its geometry), per piece string (every place that gives it) and per path (the decompositions
          with the fewest pieces and one more, at most PATHS_KEPT per word and run, with the relations between
          consecutive pieces). relation() computes the relation of any two places.

Changes   30 Oct 2026 (battery, phase 3a): run(sources) for the battery takes only the 200 commonest words of the
          book from the battery's setting (the transcription; the atlas reads every word in the canon's fixed
          readings, so the alphabet profile does not reach it) and writes no file; f66r (his reading through
          page_readings, outside box.sources) and the files stay with main().

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_atlas.py > wheel_atlas_run.txt
"""

from __future__ import annotations

import json
import itertools
import page_readings
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from box import result
from box import sources
from box.wheel.atlas import Word
from box.wheel.atlas import Path_
from box.wheel.atlas import Place
from box.wheel.atlas import Units
from box.wheel.atlas import Wheel
from box.wheel.atlas import render
from box.wheel.atlas import Reading
from box.wheel.atlas import relation
from box.wheel.atlas import PathTable
from box.wheel.atlas import fmt_angle
from box.wheel.atlas import PieceIndex
from box.wheel.atlas import fmt_signed
from box.wheel.atlas import load_wheel
from box.wheel.atlas import word_readings

COST = "light"
ALPHABET_AWARE = False
TOP = 200
KINDS = "PCLR"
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
FORWARD = "forward"
BACKWARD = "backward"
NO_LETTERS = "no_letters"
RS_HOOK = "rs_hook"


def main() -> None:
    wheel = load_wheel()
    index = PieceIndex(wheel)
    words = {"f66r": f66r_words(), "top200": top_words(book_text(sources.using()))}
    records: list[dict] = [{**item.record(), **{k: v for k, v in wheel.geometry(item).items() if not k.endswith("_text")}} for item in wheel.items]
    used_pieces: set[Units] = set()
    print(f"wheel: {len(wheel.items)} items ({', '.join(f'{ring} {n}' for ring, n in Counter(i.ring for i in wheel.items).items())}); piece strings forward {index.size(False)}, with backwards {index.size(True)}")
    print(f"words: f66r {len(words['f66r'])} distinct (RemoteFox's reading, remotefox/cteni/f66r.txt), top {TOP} of the book (box.sources: {sources.using().describe()})")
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


def run(setting: sources.Sources) -> result.Result:
    """The battery: the 200 commonest words of the book, how many pieces the fewest decomposition takes."""
    index = PieceIndex(load_wheel())
    text = book_text(setting)
    words = top_words(text)
    atlases = [atlas_of(word, index) for word in words]
    print_run("top200", atlases)
    fewest = [atlas.runs[FORWARD].best for atlas in atlases]
    tokens = sum(word.count for word in words)
    numbers = [result.Number("words", len(words), "", "slov"), result.Number("tokens", tokens, "", "výskytů")]
    shares = []
    for pieces, label in ((1, "jedním kusem"), (2, "dvěma kusy"), (3, "třemi kusy")):
        chosen = [word for word, best in zip(words, fewest) if best is not None and best[0] == 0 and best[1] == pieces]
        share = sum(word.count for word in chosen) / tokens
        shares.append(f"{label} {result.czech(share)}")
        numbers += [result.Number(f"types {pieces}", len(chosen), "", f"slov složených {label}"), result.Number(f"tokens {pieces}", share, "", f"podíl výskytů složených {label}")]
    more = sum(word.count for word, best in zip(words, fewest) if best is not None and (best[0] > 0 or best[1] > 3)) / tokens
    missing = sum(1 for best in fewest if best is not None and best[0] > 0)
    numbers += [result.Number("tokens more", more, "", "podíl výskytů se 4 a více kusy nebo s chybějícím znakem"), result.Number("missing", missing, "", "slov, kterým na kole chybí znak")]
    return result.Result(
        name="wheel_atlas",
        title="Atlas kola: z kolika kusů se skládají běžná slova",
        question="Z kolika kusů položek kola f57v (nejmenší rozklad) se skládá 200 nejčastějších slov knihy?",
        sentence=f"Ze {len(words)} nejčastějších slov knihy ({tokens} výskytů) se podle výskytů skládá {', '.join(shares)}; 4 a více kusy nebo s chybějícím znakem {result.czech(more)} ({missing} slov má znak, který kolo nemá).",
        numbers=tuple(numbers),
        null="žádná: atlas ke čtení, ne míra (každý znak stojí na kole pětkrát a víc, složit jde skoro cokoli)",
        check=result.Check(None, "žádná, popis; rozklady ručně ověřené v tests/test_wheel_atlas.py."),
        verdict=result.DESCRIPTION,
        reads="200 nejčastějších zapsaných slov knihy (všechny druhy lokusů), čtení skládá box.wheel.atlas v pevných čteních kanonu (profil abecedy se neuplatní)",
        banner=sources.banner(text),
    )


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


def book_text(setting: sources.Sources) -> sources.Text:
    """The whole book, every kind of locus, words with an unreadable glyph left out."""
    return setting.pages(kind=KINDS, layers=("unreadable",))


def top_words(text: sources.Text) -> list[Word]:
    """The TOP commonest written words (main spellings) of a text, book_text by the callers."""
    counts = Counter(word.written for word in text.words())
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
        "top200": f"Text: celá kniha přes `box.sources` (f49v a f66r v čtení RemoteFoxe, jinde ZL), všechny druhy lokusů, slova s nečitelným znakem vynechaná; {TOP} nejčastějších zapsaných tvarů.",
    }[source]
    lines = [f"# Atlas kola: {title}", "", "Každé slovo složené z kusů kola f57v, od nejmenšího počtu kusů. Kus je celá položka prstence, její začátek nebo konec, kus uvnitř položky, nebo jeden znak (značka nebo znak řady sedmnácti). Žádná statistika, žádná nula: atlas na čtení. Skript `scripts/analysis/kolo/wheel_atlas.py`, plný výpis `data/wheel_atlas_run.txt` (až pět rozkladů na slovo a jejich počet), pro program `data/wheel_atlas_paths.jsonl`.", "", origin, "", "Abeceda kola podle kanonu, čtení po výskytu: `ch` = `ee`, lavice s vysokým znakem `kee` / `eke` / `eek`, `sh` = lavice se `s`, `r` nebo `d` (9 čtení), rodina `a` jeden znak (`aiin`, `ar`, `al` …), `k` ≠ `t`, `f` ≠ `p`, `r` ≠ `s`. Slovo bere čtení, které kolo složí nejmíň kusy; které to bylo, je v poznámce. Kusy jen dopředu; pozpátku a `r`/`s` prohozené zvlášť v poznámce, když dají míň kusů.", ""]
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


CATEGORIES = {
    "whole": "Celou položkou kola",
    "one_piece": "Jedním kusem položky (začátek, konec nebo vnitřek)",
    "halves": "Z půlek a celých položek, bez jednotlivých písmen",
    "mixed": "Kusy i jednotlivá písmena",
    "letters": "Jen z jednotlivých písmen",
    "missing": "Se znakem, který na kole není",
}


@dataclass
class Run:
    """The result of one way of decomposing a word: the least (missing signs, pieces), the kept paths, exact counts."""

    best: tuple[int, int] | None
    kept: list[Path_]
    exact: int
    exact_more: int
    capped: bool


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
