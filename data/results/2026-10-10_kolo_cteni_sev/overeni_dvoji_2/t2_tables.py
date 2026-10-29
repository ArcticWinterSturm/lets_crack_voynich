"""
Step 2 of the check: how free was the choice of the table? Every table of the menu that makes the three writings
of the opening one row.

Asked     Of all 2^14 tables of the menu (menu.py): which make the first three words of ring 3, f66r.50 and
          f86v5.7 the same row of three keys ('sufficient'), which of those are minimal (no entry can be left
          out), and how many entries the smallest need. The reader's table of the built-on part is
          place + start + E + D + P.
Beside    For every minimal table: what the three writings share under it, how many different keys the book has
          under it and how many rows of three are held in two lines (the same counts the proposal gives for its
          own table), and in how many other lines of the book the shared row stands.
          And what the nine words say about the start itself: in how many of the three places the three
          writings carry the same start, and what the seam table of the premise gives there.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t2_tables_run.txt
"""

from __future__ import annotations

import menu
import strip
import word_parts

BUILT_ON = ("f57v.R3", "f66r.50", "f86v5.7")


def main() -> None:
    lines = strip.book("clean", "computed")
    by_name = {line.where: line for line in lines}
    openings = [[word for word in by_name[name].words if word is not None][:3] for name in BUILT_ON]

    print("########## the nine words, part by part (word_parts: start | core | ending)")
    for name, words in zip(BUILT_ON, openings):
        cut = ["|".join("".join(part) or "-" for part in word_parts.split(strip.glyphs(word.text))) for word in words]
        print(f"   {name:9} {' '.join(word.written for word in words):26} place letter {words[0].written[: len(words[0].written) - len(words[0].text)] or '-':2} {'   '.join(cut)}")
    for place in range(3):
        starts = ["".join(word_parts.split(strip.glyphs(words[place].text))[0]) or "-" for words in openings]
        print(f"   word {place + 1}: starts {starts}, the same in all three: {len(set(starts)) == 1}")

    sufficient = [table for table in menu.tables() if one_row(openings, table)]
    minimal = [table for table in sufficient if not any(other < table for other in sufficient)]
    print(f"\n########## {2 ** len(menu.ENTRIES)} tables of {len(menu.ENTRIES)} entries; {len(sufficient)} make the three writings one row; {len(minimal)} of them are minimal")
    by_size: dict[int, int] = {}
    for table in sufficient:
        by_size[len(table)] = by_size.get(len(table), 0) + 1
    print(f"   sufficient tables by number of entries: {dict(sorted(by_size.items()))}")
    print(f"   the reader's table of the built-on part ({' '.join(sorted(menu.READER_USED))}) is sufficient: {menu.READER_USED in sufficient}, minimal: {menu.READER_USED in minimal}")

    print("\n   minimal tables, smallest first: entries | what the three writings share | different keys in the book | rows of three held in two lines | other lines holding the shared row")
    words = [word for line in lines for word in line.words if word is not None and not word.mark]
    for table in sorted(minimal, key=lambda table: (len(table), sorted(table))):
        cache: dict[tuple[str, str], str] = {}
        rows = [[None if word is None or word.mark else cached(cache, word, table) for word in line.words] for line in lines]
        held = strip.held(strip.windows(rows))
        shared = tuple(menu.key(word, table) for word in openings[0])
        elsewhere = len({number for number, _ in strip.windows(rows).get(shared, [])}) - 3
        different = len({cached(cache, word, table) for word in words})
        print(f"   {len(table)}  {' '.join(entry for entry in menu.ENTRIES if entry in table):34} | {' '.join(shared):22} | {different:5} | {len(held):5} | {elsewhere}")

    print("\n   how often each entry is in a minimal table: " + ", ".join(f"{entry} {sum(entry in table for table in minimal)}" for entry in menu.ENTRIES))
    without_start = [table for table in minimal if "start" not in table]
    print(f"   minimal tables that do NOT strike the start: {len(without_start)} of {len(minimal)}")
    print(f"   minimal tables with neither E nor D (the two entries for e against ee and ey against edy): {sum(1 for table in minimal if 'E' not in table and 'D' not in table)}")


def one_row(openings: list[list[strip.Word]], table: frozenset[str]) -> bool:
    return len({tuple(menu.key(word, table) for word in words) for words in openings}) == 1


def cached(cache: dict[tuple[str, str], str], word: strip.Word, table: frozenset[str]) -> str:
    if (word.text, word.written) not in cache:
        cache[word.text, word.written] = menu.key(word, table)
    return cache[word.text, word.written]


if __name__ == "__main__":
    main()
