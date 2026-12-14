"""Cross-check the separate optima and the sensitivity to literal marker sites."""

from pathlib import Path
import sys


def load(root, mode):
    lines = (root / f"{mode}_run.txt").read_text().splitlines()
    result = {row[0]: tuple(map(int,row[1:])) for line in lines if (row := line.split())[0].startswith("latin_")}
    assert len(result) == 25
    return result


def main(root):
    modes = "plain runs ey edy shuffle second units edge edge_runs".split()
    runs = {mode: load(root,mode) for mode in modes}
    plain = runs["plain"]
    print("order comparisons, number of books with higher surplus under the project order")
    for mode in ("shuffle","second"):
        print(mode, sum(v[1] > runs[mode][name][1] for name,v in plain.items()))
    for mode,r in runs.items():
        assert r.keys() == plain.keys()
        print(mode, "books reaching target", sum(row[1]>=0 for row in r.values()))
    print("plain passes, surpluses in plain, ey, edy, units, edge")
    for name,row in plain.items():
        if row[1]>=0:
            print(name, *(runs[m][name][1] for m in ("plain","ey","edy","units","edge")))
    # Each input letter writes at least one unit. Raising the target by k
    # decreases every path's surplus by at least k times the input length.
    unit = runs["units"]
    print("input, surplus at 602, length, hits, attained numerator, upper bound at denominator 163067")
    for name,(n,score,size,hits) in unit.items():
        if score>=0:
            print(name,n,score,size,hits,163067*hits//size,602+score//n)
        new = runs["edge"][name][1]
        assert score-16*size <= new <= score-16*n
    for extra in (0,1,4,5,16,17):
        reached = sum(v[1] >= extra*v[2] for v in unit.values())
        possible = sum(v[1] >= extra*v[0] for v in unit.values())
        print(602+extra,"verified lower and upper book counts",reached,possible)
    print("closest books below target at 618, name and surplus")
    for mode in ("edge","edge_runs"):
        print(mode, sorted(((name,v[1]) for name,v in runs[mode].items()),key=lambda z:-z[1])[:2])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
