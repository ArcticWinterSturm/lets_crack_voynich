"""Decode A21 openings from all starting positions without dropping a single path."""

from collections import Counter, defaultdict
from functools import lru_cache
from readers import ROOT, Path, argparse, alphabets, reader, segment, POS, np, HOMES, SIGNS, save, LETTERS
from box import sources
from box.language import attached


def panel():
    candidates = {c.location: c for c in attached.candidates()}
    assert Counter(c.scope for c in candidates.values()) == {"paragraph": 324, "line": 801}
    it = {line[0].locus: line for line in sources.lines("it", kind="P")}
    rows = []
    for line in sources.lines("zl", kind="P"):
        other = it.get(line[0].locus, [])

        def clean(t):
            return not t.uncertain and "?" not in t.written

        def agrees(j):
            return j < len(other) and clean(other[j]) and line[j].written == other[j].written

        for i, t in enumerate(line):
            loc = t.locus + "." + str(i + 1)
            if t.page in ("f57v", "f66r") or not clean(t):
                continue
            if loc in candidates:
                c = candidates[loc]
                scope = c.scope
                sign = c.letter
                assert not i and c.base == t.written[1:]
            elif i:
                scope = "inside"
                sign = t.written[:1]
            else:
                continue
            if not sign or sign not in SIGNS:
                continue
            following = i + 1 < len(line) and line[i + 1].before == " " and clean(line[i + 1])
            rows.append(
                dict(
                    loc=loc,
                    scope=scope,
                    hand=t.hand,
                    language=t.language,
                    sign=sign,
                    word=t.written,
                    agree=int(agrees(i)),
                    next=line[i + 1].written if following else "-",
                    both=int(following and agrees(i) and agrees(i + 1) and other[i + 1].before == " "),
                )
            )
    return rows


@lru_cache(None)
def cut(abc, text):
    try:
        return tuple(abc.index(w) for w in segment(abc, text))
    except ValueError:
        return ()


def prepare(abc, rows):
    data = []
    for r in rows:
        a = cut(abc, r["word"])
        if not a or abc[a[0]] != r["sign"]:
            continue
        b = cut(abc, r["next"])
        data.append(dict(**r, first=a, second=b))
    return data


def follow(maps, seq):
    x = POS
    for i in seq:
        x = maps[i, x]
    return x


def errors(maps):
    # All starts and every possible missing unit once. Since the inverse
    # is total, this is also every possible missed input at each state.
    missed = maps.ravel()
    original = np.tile(POS, len(maps))
    ok = missed != original
    return missed[ok], original[ok]


def record(r, maps, err, cache):
    a, b = r["first"], r["second"]

    def summary(seq):
        if seq not in cache:
            x = follow(maps, seq)
            cache[seq] = (len(set(x)), int(np.sum(x[err[0]] == x[err[1]])))
        return cache[seq]

    sa, ea = summary(a[:1])
    sw, ew = summary(a)
    sb, eb = summary(a[1:])
    sn, en = summary(a + b) if b else ("-", "-")
    return dict(
        after_sign=sa,
        after_word=sw,
        without_sign=sb,
        after_next=sn,
        changed=len(err[0]),
        repaired_sign=ea,
        repaired_word=ew,
        repaired_base=eb,
        repaired_next=en,
    )


def summarize(rows, abc, mode, h, results):
    keys = ("hand", "language", "sign")
    q = abc.index("q")
    for scope in ("paragraph", "line", "inside_q"):
        pool = [
            (r, x)
            for r, x in zip(rows, results)
            if (r["scope"] == scope if scope != "inside_q" else r["scope"] == "inside" and r["sign"] == "q")
        ]
        for sign in sorted({r["sign"] for r, x in pool}) + ["all"]:
            if sign == "all" and scope == "inside_q":
                continue
            for sample in ("zl", "agreement", "noq"):
                subset = [
                    (r, x)
                    for r, x in pool
                    if sign in ("all", r["sign"])
                    and (sample != "agreement" or r["agree"])
                    and (sample != "noq" or q not in r["first"])
                ]
                if not subset:
                    continue
                vals = [x for r, x in subset]
                two = [
                    x
                    for r, x in subset
                    if r["second"]
                    and (sample != "agreement" or r["both"])
                    and (sample != "noq" or q not in r["second"])
                ]
                yield dict(
                    mode=mode,
                    home=h + 1,
                    scope=scope,
                    sign=sign,
                    sample=sample,
                    n=len(vals),
                    immediate=sum(x["after_sign"] == 1 for x in vals),
                    merged=sum(x["after_word"] == 1 for x in vals),
                    median=float(np.median([x["after_word"] for x in vals])),
                    base_merged=sum(x["without_sign"] == 1 for x in vals),
                    errors=sum(x["changed"] for x in vals),
                    at_sign=sum(x["repaired_sign"] for x in vals),
                    at_word=sum(x["repaired_word"] for x in vals),
                    at_base=sum(x["repaired_base"] for x in vals),
                    n2=len(two),
                    merged2=sum(x["after_next"] == 1 for x in two),
                    at_next=sum(x["repaired_next"] for x in two),
                )


def matched(rows, abc, mode, h, results):
    q = abc.index("q")
    for sample in ("zl", "agreement", "noq", "literal"):
        groups = defaultdict(list)
        for r, v in zip(rows, results):
            if sample == "agreement" and not r["agree"]:
                continue
            if sample == "noq" and q in r["first"]:
                continue
            k = r["hand"], r["language"], r["sign"], r["word"] if sample == "literal" else len(r["first"])
            groups[k].append((r, v))
        for scope in ("paragraph", "line"):
            pool = []
            for g in groups.values():
                controls = [x for r, x in g if r["scope"] == "inside"]
                if not controls:
                    continue
                active = [x for r, x in g if r["scope"] == scope]
                if not active:
                    continue
                if sample == "literal":
                    assert len({x["after_word"] for x in active + controls}) == 1
                pool.append((active, controls))
            if not pool:
                continue
            for digit, metric in enumerate(("after_word", "repaired_word", "after_sign")):

                def measure(x):
                    if digit == 1:
                        return x[metric] / x["changed"]
                    return float(x[metric] == 1)

                n = sum(len(a) for a, b in pool)
                obs = sum(measure(x) for a, b in pool for x in a) / n
                expected = sum(len(a) * sum(map(measure, b)) / len(b) for a, b in pool) / n
                yield dict(
                    mode=mode,
                    home=h + 1,
                    scope=scope,
                    sample=sample,
                    metric=metric,
                    groups=len(pool),
                    openings=n,
                    inside=sum(len(b) for a, b in pool),
                    observed=round(obs, 6),
                    matched=round(expected, 6),
                    difference=round(obs - expected, 6),
                )


def run(out):
    rows = panel()
    print("before", Counter(r["scope"] for r in rows))
    summary = []
    comparison = []
    detail = []
    traces = []
    for mode, abc in alphabets():
        data = prepare(abc, rows)
        for h in HOMES:
            maps, plain = reader(abc, h)
            err = errors(maps)
            cache = {}
            results = [record(r, maps, err, cache) for r in data]
            for r, x in zip(data, results):
                if r["scope"] != "inside":
                    detail.append(
                        dict(mode=mode, home=h + 1, **{k: v for k, v in r.items() if k not in ("first", "second")}, **x)
                    )
            new = list(summarize(data, abc, mode, h, results))
            for r in new:
                if r["sample"] == "zl" and r["sign"] in ("all", "p", "q"):
                    print(
                        mode,
                        h + 1,
                        r["scope"],
                        r["sign"],
                        r["n"],
                        r["merged"],
                        "repair",
                        round(r["at_word"] / r["errors"], 3),
                    )
            summary += new
            comparison += list(matched(data, abc, mode, h, results))
            for word in ("pdaiin", "ydaiin", "daiin", "ychedy", "qokeedy"):
                a = cut(abc, word)
                x = POS
                for i, u in enumerate(a, 1):
                    letters = plain[u, x]
                    x = maps[u, x]
                    traces.append(
                        dict(
                            mode=mode,
                            home=h + 1,
                            word=word,
                            step=i,
                            unit=abc[u],
                            inputs=len(set(letters)),
                            states=len(set(x)),
                            destinations=" ".join(f"{j+1}={n}" for j, n in sorted(Counter(x).items())),
                        )
                    )
    save(out / "openings.tsv", detail)
    save(out / "recovery.tsv", summary)
    save(out / "matched.tsv", comparison)
    save(out / "traces.tsv", traces)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
