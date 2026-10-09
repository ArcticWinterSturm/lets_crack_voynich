"""
Play, nothing measured: the lines of f66r word by word, every word split into beginning, core and ending by
the rules of the project, and the joint of every two neighbours (last glyph | first glyph).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import word_parts
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def split(word: str) -> str:
    start, core, ending = word_parts.split(glyphs(word))
    return f"{''.join(start) or '-'}·{''.join(core) or '-'}·{''.join(ending) or '-'}"


def main() -> None:
    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r"]
    for line in text:
        print(f"{line.number:>3} {line.locus_type:<3} {' '.join(line.words)}")
        if not line.locus_type.startswith("P"):
            continue
        print("        " + "  ".join(split(word) for word in line.words))
        joints = [f"{glyphs(first)[-1]}|{glyphs(second)[0]}" for first, second in zip(line.words, line.words[1:]) if glyphs(first) and glyphs(second)]
        print("        joints: " + " ".join(joints))


if __name__ == "__main__":
    main()
