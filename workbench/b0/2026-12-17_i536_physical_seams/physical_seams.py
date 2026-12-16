#!/usr/bin/env python3
"""Reproduce the I536 physical-gap follow-up with pinned inputs, stdlib only."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import sys
from typing import NamedTuple
from urllib.request import Request, urlopen
from zipfile import ZipFile

COMMIT = "b0c400f85d60f945ccb71a2ba5439a18acf0af2f"
CORPUS = f"https://raw.githubusercontent.com/Bystroushaak/lets_crack_voynich/{COMMIT}/data/corpus/"
EXPLORER = "https://simoneresearch.com/research/voynich/explorer/voynich-explorer-data-v1.zip"
ZL_SHA = "1dc178227db77ef21521a3d0036718d6514cefe1c0439a2aa05cc7507799817f"
IT_SHA = "96a9bd0426ad0a767c43dbc3767b37538dcd259089bace67131e431d0db8ae84"
ZIP_SHA = "ab1a2a3d9d559a04412c9c694636c92eedcbcd67dcf467a6bf56312b5af59fc6"
HANDS = ("1", "2", "3")


class Seam(NamedTuple):
    hand: str
    sheet: str
    training: bool
    page: str
    quartile: int
    y: bool
    qo: bool
    gap: float
    next_gap: float
    ambiguous: bool
    agreed_break: bool
    coordinate: tuple


def checked(path, url, digest):
    if path is None:
        req = Request(url, headers={"User-Agent": "voynich-seam-replay/1"})
        with urlopen(req, timeout=45) as response:
            content = response.read()
    else:
        content = path.read_bytes()
    actual = hashlib.sha256(content).hexdigest()
    if actual != digest:
        raise ValueError(f"SHA-256 mismatch for {path or url}: {actual} != {digest}")
    return content


def read_tokens(content):
    lines = defaultdict(list)
    for row in csv.DictReader(io.StringIO(content.decode("utf-8"), newline=""), delimiter="\t"):
        if row["kind"] == "P":
            lines[row["page"] + "." + row["locus"]].append((row["written"], row["before"], row["hand"]))
    return lines


def join_line(line):
    breaks = {".": set(), ",": set(), "/": set()}
    text = ""
    for word, before, _ in line:
        if text and before in breaks:
            breaks[before].add(len(text))
        text += word
    return text, breaks


def geometry(zl, it, bundle):
    found = []
    agreed_lines = 0
    for name in sorted(n for n in bundle.namelist() if n.startswith("data/v1/folio/") and n.endswith(".json")):
        d = json.loads(bundle.read(name))
        hand, sheet = str(d["hand"]), str(d["bifolio"])
        if hand not in HANDS or not sheet:
            continue
        train = (hashlib.sha256(sheet.encode()).digest()[0] & 1) == 0
        words_by_line, glyphs_by_word = defaultdict(list), defaultdict(list)
        for ordinal, token in enumerate(d["words"]):
            words_by_line[token[1]].append(ordinal)
        for glyph in d["glyphs"]:
            glyphs_by_word[glyph[0]].append(glyph)
        for ln, line in enumerate(d["lines"]):
            tag, kind, _, _, baseline = line
            if kind != "P" or not baseline or not baseline[4] or baseline[-1] is not None:
                continue
            if tag not in zl or tag not in it:
                continue
            ztext, zbreak = join_line(zl[tag])
            itext, ibreak = join_line(it[tag])
            if ztext != itext or not (ztext.isascii() and ztext.islower() and ztext.isalpha()):
                continue
            if zbreak["/"] or ibreak["/"]:
                continue
            glyphs = []
            offset = 0
            for w in words_by_line[ln]:
                for _, glyph, box, tier, *_ in glyphs_by_word[w]:
                    glyphs.append((offset, glyph, box, tier))
                    offset += len(glyph)
            if "".join(g[1] for g in glyphs) != ztext:
                continue
            agreed_lines += 1
            for j in range(1, len(glyphs) - 1):
                (_, previous, a, ta), (pos, current, b, tb), (_, following, c, tc) = glyphs[j - 1:j + 2]
                if None in (a, b, c) or any(t not in ("T1", "TA") for t in (ta, tb, tc)):
                    continue
                if not a[0] < b[0] < c[0]:
                    continue
                gap = (b[0] - a[2]) / baseline[4]
                next_gap = (c[0] - b[2]) / baseline[4]
                if min(gap, next_gap) < -1 or max(gap, next_gap) > 2.5:
                    continue
                hard = int(pos in zbreak["."]) + int(pos in ibreak["."])
                ambiguous = hard == 1 or pos in zbreak[","] or pos in ibreak[","]
                found.append(Seam(
                    hand, sheet, train, tag.split(".")[0], int(4 * (j / (len(glyphs) - 1))),
                    previous == "y", current == "q" and following == "o",
                    gap, next_gap, ambiguous, hard == 2, (d["service"], tuple(a), tuple(b)),
                ))
    if len({r.coordinate for r in found}) != len(found):
        raise ValueError("Duplicate physical gap coordinates in pinned geometry inputs")
    return found, agreed_lines


def numbers(pairs, expected=None):
    c = Counter(pairs)
    n = sum(c.values())
    y, qo, both = c[True, True] + c[True, False], c[True, True] + c[False, True], c[True, True]
    if expected is None:
        expected = y * qo / n if n else 0.0
    return [n, y, qo, both, f"{expected:.6f}", f"{both / expected:.4f}" if expected else "NA"]


def local_expected(rows):
    strata = defaultdict(list)
    for r in rows:
        strata[r.page, r.quartile].append(r)
    return sum(sum(r.y for r in group) * sum(r.qo for r in group) / len(group) for group in strata.values())


def analyze(zl, it, bundle, out):
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(("panel", "hand", "eligible", "left_y", "right_qo", "joint", "expected", "ratio"))
    for name, data in (("ZL", zl), ("IT", it)):
        for hand in HANDS:
            pairs = (
                (a[0].endswith("y"), b[0].startswith("qo"))
                for words in data.values() if words[0][2] == hand
                for a, b in zip(words, words[1:]) if b[1] in (".", ",")
            )
            writer.writerow((name + "_all_I536", hand, *numbers(pairs)))
    rows, lines = geometry(zl, it, bundle)
    n_train = sum(r.training for r in rows)
    train_sheets = {r.sheet for r in rows if r.training}
    test_sheets = {r.sheet for r in rows if not r.training}
    print(f"{lines} eligible lines; {len(rows)} sites, {n_train}/{len(rows)-n_train} train/test; "
          f"{len(train_sheets)}/{len(test_sheets)} train/test bifolia", file=sys.stderr)
    for hand in HANDS:
        train_gaps = sorted(r.gap for r in rows if r.hand == hand and r.training
                            and not (r.y or r.qo or r.ambiguous or r.agreed_break))
        held = [r for r in rows if r.hand == hand and not r.training]
        for quantile in (0.95, 0.99):
            threshold = train_gaps[math.ceil(quantile * len(train_gaps)) - 1]
            optical = [r for r in held if r.gap > threshold and r.next_gap <= threshold]
            writer.writerow((f"geometry_only_p{int(quantile*100)}", hand,
                             *numbers((r.y, r.qo) for r in optical)))
            if quantile == 0.95:
                agreed = [r for r in optical if r.agreed_break and not r.ambiguous]
                writer.writerow(("geometry_plus_agreement_p95", hand, *numbers((r.y, r.qo) for r in agreed)))
                writer.writerow(("geometry_plus_agreement_p95_local", hand,
                                 *numbers(((r.y, r.qo) for r in agreed), local_expected(agreed))))
                sheets = {r.sheet for r in agreed}
                ratios = []
                for sheet in sorted(sheets):
                    keep = [r for r in agreed if r.sheet != sheet]
                    ratios.append(sum(r.y and r.qo for r in keep) / local_expected(keep))
                print(f"Hand {hand}: leave-one-bifolio ratios {min(ratios):.3f}–{max(ratios):.3f} "
                      f"({len(sheets)} test bifolia)", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zl", type=Path, help="local copy of SHA-pinned ZL tokens TSV")
    parser.add_argument("--it", type=Path, help="local copy of SHA-pinned IT tokens TSV")
    parser.add_argument("--explorer-zip", type=Path, help="local copy of SHA-pinned Explorer bulk ZIP")
    args = parser.parse_args()
    try:
        zl = read_tokens(checked(args.zl, CORPUS + "tokens.tsv", ZL_SHA))
        it = read_tokens(checked(args.it, CORPUS + "tokens_it.tsv", IT_SHA))
        with ZipFile(io.BytesIO(checked(args.explorer_zip, EXPLORER, ZIP_SHA))) as bundle:
            analyze(zl, it, bundle, sys.stdout)
    except (OSError, ValueError) as e:
        parser.exit(1, f"{e}\n")


if __name__ == "__main__":
    main()
