"""Actual collision witnesses, counterexample prefixes and the site panel."""

import re
from collections import Counter
from inner_keys import ROOT, Path, inner, LETTERS, START, move, decode, encode, read, save, intervals, segment, argparse
from reset_pairs import corpus, UNIT, runs


def example(h, key, clash):
    x, y = [part.split() for part in clash.split(" = ")]
    for prefix in [""] + list(LETTERS):
        lead = encode(h, key, START, prefix)
        msgs = []
        for tail in (x, y):
            msg = decode(h, key, START, ([lead] if lead else []) + tail + ["qo"])
            if msg is None:
                break
            msgs.append(msg)
        if len(msgs) == 2:
            text = lead + "".join(x) + "qo"
            assert msgs[0] != msgs[1]
            for msg in msgs:
                s = START
                output = ""
                for c in msg:
                    k = LETTERS.index(c)
                    p, r = inner(h)[k][key[k]][0]
                    j = (s + p - h) % 68
                    if j in (18, 52):
                        output += "qo"
                        s = START
                    else:
                        output += key[k]
                        s = j
                assert s == START and output == text
            return dict(first=msgs[0], second=msgs[1], joined=text)
    return None


def panel():
    zl = corpus("zl")
    it = corpus("it")
    paired = {}
    for loc, line in zl.items():
        alt = it.get(loc, [])
        paired[loc] = [
            dict(
                r,
                clean=r["clean"] and j < len(alt) and alt[j]["clean"] and r["word"] == alt[j]["word"],
                space=r["space"] and j < len(alt) and alt[j]["space"],
            )
            for j, r in enumerate(line)
        ]
    for sample, book in (("zl", zl), ("agreement", paired)):
        for group in runs(book):
            text = "".join(t["word"] for t in group)
            first = group[0]
            yield sample, first["page"], first["locus"], first["fold"], first["position"], text


def run(out):
    records = []
    traces = []
    failures = []
    for r in read(out, "keys.tsv"):
        h = int(r["home"]) - 1
        key = tuple(r["units"].split())
        if r["collision"] != "-":
            trial = example(h, key, r["collision"])
            if trial:
                records.append(dict(id=r["id"], **trial))
            else:
                failures.append(r["id"])
            continue
        # The only q is in qo and the prefix after it is forced
        # or blocked. Require that no longer unit could finish it.
        assert not any("q" in w for w in key)
        s = START
        for i, c in enumerate("keedy"):
            starts = [w for w in key if w[0] == c]
            assert starts in ([], [c])
            if not starts:
                traces.append(
                    dict(
                        id=r["id"],
                        index=i + 1,
                        intended=c,
                        before=s + 1,
                        input="-",
                        spoke="-",
                        actual="missing",
                        after="-",
                    )
                )
                break
            k = key.index(c)
            w, p, ring, j = move(h, key, s, k)
            traces.append(
                dict(
                    id=r["id"],
                    index=i + 1,
                    intended=c,
                    before=s + 1,
                    input=LETTERS[k],
                    spoke=p + 1,
                    actual=w,
                    after=j + 1,
                )
            )
            s = j
            if w != c:
                break
        else:
            raise AssertionError
    print(
        "actual collisions",
        len(records),
        "unresolved",
        len(failures),
        "home 32 g and m",
        set(inner(31)[6]),
        set(inner(31)[10]),
    )
    assert set(inner(31)[6]) == set(inner(31)[10]) == {"d"}
    save(out / "collisions.tsv", records)
    save(out / "keedy.tsv", traces)
    prefix = []
    counts = Counter()
    for sample, page, loc, fold, first, text in panel():
        marks = [m.end() for m in re.finditer("qo", text)]
        for a, b in zip(marks, marks[1:]):
            counts[sample, "held" if fold == 0 else "train", text[a:b]] += 1
        for m in re.finditer("qokeedy", text):
            prefix.append(dict(sample=sample, page=page, locus=loc, first_word_of_run=first, offset=m.start() + 1))
    for sample in ("zl", "agreement"):
        sub = [r for r in prefix if r["sample"] == sample]
        print(sample, len(sub), "lines", len({r["locus"] for r in sub}), "pages", len({r["page"] for r in sub}))
        for r in intervals(sample):
            assert sum(counts[sample, part, r["interval"]] for part in ("held", "train")) == int(r["sites"])
    save(out / "prefix.tsv", prefix)
    save(out / "panel.tsv", [dict(sample=s, part=p, interval=t, sites=n) for (s, p, t), n in sorted(counts.items())])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
