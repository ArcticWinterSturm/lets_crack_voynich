"""
The cut over the space (move_reader, Across) through untwist_tongues.judged (scored by the triples of Latin): the
text, its nulls (the words of a line in another order), planted Latin, and the battery (on the text where it
stands MARGIN above its nulls; with --whole-way on the text and the plant always), piece by piece.

Run from data/:
  PYTHONPATH=../scripts:.. ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-23_autokey/across_pieces.py --nulls 4 none one.sum.line.5
"""

import json
import argparse

from analysis.slovo import untwist_tongues as tongues


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--nulls", type=int, default=tongues.NULLS)
    parser.add_argument("--whole-way", action="store_true", help="the battery on the text and the plant for every piece")
    parser.add_argument("rules", nargs="+")
    args = parser.parse_args()
    tongues.NULLS = args.nulls
    for rule in args.rules:
        piece = tongues.Piece("across", rule)
        found = tongues.judged(piece, whole_way=args.whole_way)
        for name in ("rows", "letters", "key"):
            found.pop(name, None)
        found["planted"].pop("key", None)
        print(f"{piece.key}: {json.dumps(found, ensure_ascii=False)}", flush=True)


if __name__ == "__main__":
    main()
