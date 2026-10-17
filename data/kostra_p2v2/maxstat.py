import ast, glob, collections, pathlib
ms = collections.defaultdict(dict)
for f in glob.glob(str(pathlib.Path(__file__).resolve().parent.parent / "try" / "try_m2-try-96cb5c7c_*.txt")):
    for line in open(f):
        if line.startswith("MS "):
            p = line.split(" ", 4)
            d = ast.literal_eval(p[4].rsplit(" ", 1)[0])
            ms[p[1]][int(p[3])] = d
for dev, steps in ms.items():
    for label, ks in (("all", sorted(steps)), ("bez k0", [k for k in sorted(steps) if k])):
        best = min(steps[k]["bits"] for k in ks)
        bk = min(ks, key=lambda k: steps[k]["bits"])
        nb = [min(steps[k]["null_bits"][j] for k in ks) for j in range(19)]
        le = sum(x <= best for x in nb)
        print(dev, label, ks, "best", bk, best, "nulls min", round(min(nb), 4), "..", round(max(nb), 4), "le", le, "p", round((le + 1) / 20, 2))
    for k in sorted(steps):
        d = steps[k]
        print("  ", dev, k, d["bits"], min(d["null_bits"]), max(d["null_bits"]), sum(x <= d["bits"] for x in d["null_bits"]), d["coverage"], min(d["null_coverage"]), max(d["null_coverage"]))
