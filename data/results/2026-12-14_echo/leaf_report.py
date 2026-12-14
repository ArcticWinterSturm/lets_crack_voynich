"""Common and split offsets on two leaves. Retest the cut and one alternative reading."""

import subprocess
import sys
from pathlib import Path


def execute(work, slots, tail, common=True, aligned=False, detail=False):
    with (work / slots).open() as stream:
        return subprocess.check_output(
            [work / "leaf_joint", "0", "68", str(int(common)), str(int(aligned)), tail, str(int(detail))],
            stdin=stream,
            text=True,
        )


def report(text, full=False):
    rows = [list(map(int, l.split())) for l in text.splitlines()]
    if full:
        print(
            "h3 h4 A3 C2 A-left C-right C-alt C-both joint joint-main joint-alt joint-both separate-left separate-right separate-alt shorter-left qet qe"
        )
        for r in rows:
            if r[0] == r[1] or r[0] in [43, 46] and r[1] == 52:
                print(*r)
    print(
        "repeat",
        len(rows),
        "main",
        sum(bool(x[4] and x[5]) for x in rows),
        "linked",
        *[sum(x[i] > 0 for x in rows) for i in [8, 9, 10, 11]],
    )
    if full:
        print("linked with both right contexts", [(r[0], r[1]) for r in rows if r[11]])


def main():
    directory = Path(sys.argv[1])
    for atom in ["unit", "sign", "glyph"]:
        for runs in [0, 1]:
            for raw in [0, 1]:
                name = f"{atom}{runs}{raw}"
                tail = "qetain" if raw else "qetN"
                print(name, tail, end=" ")
                report(execute(directory, name, tail), True)
    for tail, aligned in [("qotN", False), ("qetN", True)]:
        print("sensitivity", tail, "allow alignment", aligned)
        report(execute(directory, "unit00", tail, aligned=aligned), True)
    print("linked f108 keys at common offsets, first C input normalized to zero")
    print(execute(directory, "unit00", "qetN", detail=2), end="")
    print("split offsets")
    report(execute(directory, "unit00", "qetN", False), True)
    detail = execute(directory, "unit00", "qetN", False, detail=True)
    (directory / "narrow").write_text(detail)
    rows = [l.split() for l in detail.splitlines()]
    for label, chosen in [
        ("f75", rows),
        ("also f77", [r for r in rows if r[5] == "1"]),
        ("also all nine pairs", [r for r in rows if r[5] == "1" and r[6] == "9"]),
    ]:
        print(label, "offset pairs", len({tuple(z[:2]) for z in chosen}), "assignments", len(chosen))


if __name__ == "__main__":
    main()
