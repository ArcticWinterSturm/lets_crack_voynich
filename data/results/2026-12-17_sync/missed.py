"""Show how a lost complete written unit affects two copies of a reader."""

import argparse, csv
from pathlib import Path


def tables():
    with Path(__file__).with_name("example_key.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    forward = {(int(t["start"]), t["input"]): (t["unit"], int(t["after"])) for t in rows}
    reverse = {(int(t["start"]), t["unit"]): (t["input"], int(t["after"])) for t in rows}
    assert len(forward) == len(reverse) == 68 * 17
    return forward, reverse


def run(text, start, skip):
    enc, dec = tables()
    if not text or not 1 <= skip <= len(text) or not 1 <= start <= 68 or any((start, c) not in enc for c in text):
        raise ValueError("Choose folded letters abcdefghilmnorstu, start 1–68 and a 1-based position in the message.")
    ok = bad = start
    units = []
    decoded = ""
    print("step  written  true  damaged  good state  damaged state")
    for pos, c in enumerate(text, 1):
        w, dest = enc[ok, c]
        units.append(w)
        actual, ok = dec[ok, w]
        assert c == actual and ok == dest
        if pos == skip:
            got = "-"
        else:
            got, bad = dec[bad, w]
        decoded += got
        print(f"{pos:>4}  {w:>7}  {actual:>4}  {got:>7}  {ok:>10}  {bad:>13}")
    print("units", " ".join(units))
    print("true    ", text)
    print("damaged ", decoded)
    return decoded


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--text", default="solislumen")
    p.add_argument("--start", type=int, default=12)
    p.add_argument("--skip", type=int, default=3)
    args = p.parse_args()
    try:
        run(args.text, args.start, args.skip)
    except ValueError as exc:
        p.error(str(exc))
