"""Remove repeated witnesses and restrict to openings with a matching IT transcription."""

from held import ROOT, Path, read, save, argparse, test
from starts import sources


def run(out):
    lines = {line[0].locus: line for line in sources.lines("it", kind="P")}
    rows = [r for r in read(out, "masks.tsv") if r["scope"] == "line"]
    positive = set()
    for r in read(out, "matched.tsv"):
        if r["gain"] == "1":
            positive.add(r["t"] if r["t61"] != r["t68"] else r["y"])

    def agree(r):
        line = lines.get(r["site"].rsplit(".", 1)[0], [])
        return (
            len(line) >= 2
            and line[1].before == " "
            and all(not w.uncertain and "?" not in w.written for w in line[:2])
            and [w.written for w in line[:2]] == [r["sign"] + r["base"], r["second"]]
        )

    for r in rows:
        if r["site"] in positive:
            words = lines[r["site"].rsplit(".", 1)[0]]
            print(r["site"], r["sign"] + r["base"], r["second"], "IT", *(w.written for w in words[:2]), int(agree(r)))
    result = []
    for title, subset in [
        ("without80", [r for r in rows if r["site"] != "f80v.18.1"]),
        ("without_four", [r for r in rows if r["site"] not in positive]),
        ("agreement", [r for r in rows if agree(r)]),
    ]:
        summary = []
        detail = []
        test(subset, "observed", False, 2, summary, detail)
        chosen = next(x for x in detail if x["reader"] == "bound32_reset")
        result.append(
            dict(
                panel=title,
                n=len(subset),
                readable=chosen["readable"],
                score=chosen["observed"],
                null=chosen["null"],
                selected_p=chosen["p"],
                winner=summary[0]["winner"],
                maximum_p=summary[0]["p"],
            )
        )
    save(out / "sensitivity.tsv", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
