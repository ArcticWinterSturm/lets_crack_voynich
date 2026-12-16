"""Evaluate the frozen gate, illustrate the two paths and report compatibility."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

from box.wheel import bench_reader as b
from layout import HERE, TUTORIAL, segments

FIELDS = ["seed", "writer", "reader", "segments", "letters", "errors", "recovered", "score", "null1", "null2", "null3", "key", "solution", "sample"]


def gate(ledger):
    passed = Counter()
    with ledger.open() as stream:
        fits = list(csv.DictReader(stream, delimiter="\t"))
    assert len(fits) == 16
    for seed in range(54401, 54405):
        for writer in b.MODES:
            rows = [r for r in fits if int(r["seed"]) == seed and r["writer"] == writer]
            assert len(rows) == 2 and {r["reader"] for r in rows} == set(b.MODES)
            right, wrong = sorted(rows, key=lambda r: r["reader"] != writer)
            best_null = max(float(r[f"null{i}"]) for r in rows for i in range(1, 4))
            ok = (int(right["errors"]) == 0 < int(wrong["errors"])
                  and float(right["recovered"]) >= .90
                  and float(right["score"]) > max(best_null, float(wrong["score"])))
            passed[writer] += ok
            print(seed, writer, wrong["errors"], right["recovered"], right["score"],
                  wrong["score"], best_null, ok)
    print("gate", dict(passed), min(passed.values()) >= 3)
    return min(passed.values()) >= 3


def trace(words, mode, key, tag):
    s = 0
    for word in words:
        if word == "|":
            s = 0
            continue
        try:
            letters, end = b.decode(word, s, mode)
        except ValueError:
            print(tag, mode, word, "from", s, "STOP", "mark" if b.path_of(word) else "shape")
            break
        assert b.encode(letters, s, mode) == (word, end)
        path = [str(s)]
        pieces = []
        for band, offset in zip(b.ROLES[len(letters)], letters):
            j = (s + offset) % 17
            piece, s = b.step(mode, s, band, j)
            pieces.append(piece)
            path.append(str(j) + ("*" if b.BENCH.search(piece) else ""))
            if s != j:
                path.append("home")
        print(tag, mode, word, "+".join(pieces), ">".join(path), letters,
              *(["".join(key[x] for x in letters)] if key else []))


def examples(ledger):
    with ledger.open() as stream:
        for r in csv.DictReader(stream, delimiter="\t"):
            if r["seed"] == "54401" and r["reader"] == r["writer"]:
                trace(r["sample"].split(), r["writer"], r["key"], "plant")
    for row, start, words in segments():
        label = f'{row["page"]}.{row["line"]}'
        if (label, start) in {("f26r.5", 8), ("f75r.38", 0), ("f103r.13", 0)}:
            for mode in b.MODES:
                trace(words, mode, None, label)
    line = next(s for s in Path("ZL3b-n.txt").read_text().splitlines() if s.startswith("<f66r.54,"))
    words = line.split()[1].split(".")
    assert " ".join(words).startswith(TUTORIAL)
    print(line)
    for mode in b.MODES:
        trace(words, mode, None, "f66r.54")


def accepted(word, start, mode):
    if b.path_of(word) is None:
        return False
    return any(b.project(word, s, mode)[2] == 0 for s in
               (range(17) if start is None else [start]))


def report(output):
    counts = [Counter(), Counter()]
    failures = [Counter(), Counter()]
    with (output / "words.tsv").open("w") as out:
        table = csv.writer(out, delimiter="\t", lineterminator="\n")
        table.writerow(["page", "line", "index", "split", "word", "incoming", "shape", "RESET", "CARRY"])
        for row, start, words in segments():
            split = int(row["odd"])
            c = counts[split]
            c["segments"] += 1
            prev = 0
            alive = [True, True]
            for i, w in enumerate(words, start+1):
                c["words"] += 1
                path = b.path_of(w)
                flags = [accepted(w, prev, m) for m in b.MODES]
                table.writerow([row["page"], row["line"], i, split, w, prev if prev is not None else "?",
                                int(bool(path)), *map(int, flags)])
                if not path:
                    failures[split]["shape", w] += 1
                    longer = re.sub("ai([nr])", r"aii\1", w)
                    if longer != w:
                        c["contains_ain_air"] += 1
                        c["shape_if_doubled"] += int(bool(b.path_of(longer)))
                        c["local_if_doubled_both"] += all(accepted(longer, prev, m) for m in b.MODES)
                else:
                    c["shape"] += 1
                    c["unknown_start"] += prev is None
                    if not any(flags):
                        failures[split]["marks", w] += 1
                    c[("neither", "CARRY_only", "RESET_only", "both")[2*flags[0]+flags[1]]] += 1
                    possible = [accepted(w, None, m) for m in b.MODES]
                    c["impossible_marks_any_start"] += not any(possible)
                    if all(flags) and b.BENCH.search(w):
                        c["both_with_bench"] += 1
                for j, mode in enumerate(b.MODES):
                    c[mode] += flags[j]
                    if alive[j] and not flags[j]:
                        c[mode+("_break_mark" if path else "_break_shape")] += 1
                        alive[j] = False
                    c[mode+"_prefix"] += alive[j]
                prev = path[-1] if path else None
            for j, mode in enumerate(b.MODES):
                c[mode+"_segments"] += alive[j]
                c[mode+"_whole_words"] += len(words) * alive[j]
    for i, c in enumerate(counts):
        print(i, "ain/air diagnostic", c["contains_ain_air"], c["shape_if_doubled"], c["local_if_doubled_both"])
        print(i, dict(c))
        for kind in ("shape", "marks"):
            print(kind, [(w, n) for (k, w), n in failures[i].most_common() if k == kind][:12])
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="directory for regenerated ledgers")
    parser.add_argument("pairs", type=Path, nargs="*", help="optional four plant files in seed order")
    args = parser.parse_args()
    if args.pairs and len(args.pairs) != 4:
        parser.error("supply either zero or four plant files")
    args.output.mkdir(parents=True, exist_ok=True)
    ledger = HERE / "calibration.tsv"
    if args.pairs:
        ledger = args.output / "calibration.tsv"
        with ledger.open("w") as out:
            out.write("\t".join(FIELDS)+"\n")
            for path in args.pairs:
                out.write(path.read_text())
    gate(ledger)
    report(args.output)
    examples(ledger)
