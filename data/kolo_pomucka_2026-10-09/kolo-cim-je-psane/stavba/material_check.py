"""
Does material.py read the wheel and the book the way the project does, and what does leaving f57v out of the
rules change?

Checks  (1) The words of the wheel counted in the book as written give the known 24 only on the wheel, 11
            elsewhere five times at most, 25 common (remotefox_analyza_kola.md).
        (2) The rules built again from the stored table cut the book into standing words and into pieces
            exactly as the columns of the table do (they are learned on the text of paragraphs, where f57v
            has no row).
        (3) The careful cut learned without the loci of f57v against the stored one: how many rows of the
            book and how many words of the wheel it cuts otherwise.
        (4) Every word of the wheel in every form, cut as a piece of writing of its own.

Nothing is measured here. Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/material_check.py > <this folder>/material_check_run.txt
"""

from __future__ import annotations

import corpus
import unglued
import material
from collections import Counter


def main() -> None:
    words = material.wheel_words()
    kinds = Counter(material.rarity(material.stands_elsewhere(text)) for text in dict.fromkeys(word.text for word in words))
    print(f"words of the wheel: {len(words)} standing, {sum(kinds.values())} different; by the book as written: {dict(kinds)}")
    print("by ring: " + ", ".join(f"{ring} {count}" for ring, count in Counter(word.ring for word in words).items()))
    rings = material.ring_items()
    print("items of the rings: " + ", ".join(f"ring {ring}: {len(items)} items, {sum(item.word for item in items)} words, {sum(not item.word for item in items)} marks" for ring, items in rings.items()))
    print("the row of seventeen: " + " ".join(material.row_of_seventeen()))
    print()

    found = material.rules()
    rows = [token for token in corpus.tokens() if token.page != material.WHEEL]
    other_standing = sum(corpus.cuts_to_the_end(found.pattern, found.alone, token.stem, token.noise)[1] != token.standing_stem for token in rows)
    other_pieces = sum(corpus.cuts_to_the_end(found.pattern, found.alone, token.stem, token.noise)[0] != token.pieces_stem for token in rows)
    print(f"rules built again: words standing alone {len(found.alone)}, pieces of the bucket layer {len(found.pieces)}: {' '.join(sorted(''.join(piece) for piece in found.pieces))}")
    print(f"rows of the book cut otherwise than the table: into standing words {other_standing}, to the end {other_pieces} of {len(rows)}")

    stored = unglued.manuscript_cutter()
    lost = sorted(f"{side}:{''.join(piece)}" for side, piece in stored.pieces - found.cutter.pieces)
    gained = sorted(f"{side}:{''.join(piece)}" for side, piece in found.cutter.pieces - stored.pieces)
    print(f"careful cut without f57v: pieces {len(found.cutter.pieces)} (with f57v {len(stored.pieces)}); lost {lost or 'none'}, gained {gained or 'none'}")
    clean = [token for token in rows if token.noise == "-"]
    differing = [(token.stem, token.careful_stem, " ".join("".join(part) for part in unglued.cut_by(found.cutter, "careful", unglued.glyphs(token.stem)))) for token in clean]
    differing = [entry for entry in differing if entry[1] != entry[2]]
    print(f"rows of the book the careful cut cuts otherwise without f57v: {len(differing)} of {len(clean)}: " + ", ".join(f"{stem}: [{old}] -> [{new}]" for stem, old, new in differing[:20]))
    print()

    print("every word of the wheel in every form (a piece of writing of its own); the count is how often the word stands in the book as written")
    print(f"{'word':<12}{'ring':<8}{'q':<3}{'count':>6}  {'fits':<5}" + "".join(f"{form:<18}" for form in ("careful", "loose", "standing", "bucket", "pieces")) + "careful with f57v")
    for word in words:
        fits = unglued.fits(corpus.glyphs_of(word.text, True))
        with_wheel = " ".join("".join(part) for part in unglued.cut_by(stored, "careful", unglued.glyphs(word.text)))
        cells = "".join(f"{' '.join(material.cut_in(form, word.text)):<18}" for form in ("careful", "loose", "standing", "bucket", "pieces"))
        print(f"{word.text:<12}{word.ring:<8}{word.quarter:<3}{material.stands_elsewhere(word.text):>6}  {'yes' if fits else 'no':<5}{cells}{with_wheel}")


if __name__ == "__main__":
    main()
