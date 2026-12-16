"""I545. Conditional rankings on fixed spelling pairs in held-out pages."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import paired

FORMS = {"cheky": "checkhy", "sheky": "sheckhy"}
BARE = {marked: bare for bare, marked in FORMS.items()}
FEATURES = ("ending", "previous", "quarter")
TOL = 1e-10


def source():
    with Path(paired.SOURCE).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def extract(rows, field="real"):
    sites = []
    counts = Counter()
    for r in rows:
        if r["page"] in ("f57v", "f66r") or "qokeeody qokeody qokeody qokar" in r["real"]:
            continue
        words = r[field].split()
        cuts = set() if r["breaks"] == "-" else set(map(int, r["breaks"].split(",")))
        last, total = [], 0
        for i, word in enumerate(words):
            if i == 0 or i-1 in cuts:
                last, total = [], 0
            bare = BARE.get(word, word)
            if bare in FORMS:
                counts[word, int(r["odd"])] += 1
                if last and i+1 < len(words) and i not in cuts:
                    previous = next((g for g in reversed(last) if g in paired.GALLOWS), None)
                    pos = i/(len(words)-1)
                    sites.append(dict(page=r["page"], line=r["line"], index=i+1,
                                      panel=int(r["odd"]), form=bare, mark=int(word in BARE),
                                      pos=pos, pos2=pos**2, start=int(r["start"]), end=int(r["end"]),
                                      ending=last[-1], previous="none" if previous is None else
                                      ("bench" if previous in paired.FORMS else "bare"),
                                      quarter=total % 4, before=words[i-1], actual=word, text=r[field]))
            last = paired.TOK.findall(bare)
            assert "".join(last) == bare
            total += sum(g in paired.GALLOWS for g in last)
    return sites, counts


def layout(sites):
    """Select mixed cells once. Every simulated writer preserves each quota."""
    groups = defaultdict(list)
    for i, s in enumerate(sites):
        groups[s["panel"], s["page"], s["form"]].append(i)
    y = np.array([s["mark"] for s in sites], dtype=int)
    panels = [[], []]
    for (panel, _, _), indices in groups.items():
        if 0 < sum(y[indices]) < len(indices):
            panels[panel].append(np.array(indices))
    return y, panels


def sizes(sites, panels):
    result = {}
    ok = True
    for p, cells in enumerate(panels):
        names = {sites[g[0]]["page"] for g in cells}
        forms = {sites[g[0]]["form"] for g in cells}
        result.update({f"pages{p}": len(names), f"cells{p}": len(cells),
                       f"slots{p}": sum(map(len, cells))})
        ok &= len(names) >= 4 and forms == set(FORMS)
    return dict(result, enough=int(ok))


def draw(sites, y, panels, seed, plant):
    rng = np.random.default_rng(seed)
    answer = y.copy()
    for cells in panels:
        for g in cells:
            priority = rng.random(len(g))
            if plant:
                priority += np.array([sites[i]["ending"] == "y" for i in g])
            answer[g] = 0
            answer[g[np.argsort(-priority)[:sum(y[g])]]] = 1
    return answer


def predict(sites, cells, y):
    """The training cell intercepts drop out of every test comparison."""
    base = np.array([[s[k] for k in ("pos", "pos2", "start", "end")] for s in sites])
    scores = []
    for key in (None, *FEATURES):
        x = base
        if key:
            levels = sorted({sites[i][key] for g in cells for i in g})
            x = np.column_stack((base, [[s[key] == v for v in levels] for s in sites]))
        xt = np.vstack([x[g]-x[g].mean(axis=0) for g in cells])
        yt = np.concatenate([y[g]-y[g].mean() for g in cells])
        beta = np.linalg.solve(xt.T@xt + np.eye(xt.shape[1]), xt.T@yt)
        scores.append(x@beta)
    return np.column_stack(scores)


def compare(sites, y, cells, scores):
    """All matched pairs. Rank sum equals wins against bare sites plus within-mark ties."""
    rng = np.random.default_rng(54599)
    forms = defaultdict(list)
    pooled = []
    for g in cells:
        m = int(sum(y[g]))
        draws = np.zeros((1000, len(g)))
        draws[0] = y[g]
        positions = rng.random((999, len(g))).argsort(axis=1)[:, :m]
        draws[np.arange(1, 1000)[:, None], positions] = 1
        delta = scores[g, None, :]-scores[None, g, :]
        ranks = ((delta > TOL)+0.5*(abs(delta) <= TOL)).sum(axis=1)
        acc = (draws@ranks - m*m/2)/(m*(len(g)-m))
        assert np.all((acc >= 0) & (acc <= 1))
        forms[sites[g[0]]["form"]].append(acc[0])
        pooled.append(acc)
    avg = np.mean(pooled, axis=0)
    gains = avg[:, 1:] - avg[:, :1]
    reference = gains[1:].max(axis=1)
    results = []
    for j, k in enumerate(FEATURES, 1):
        p = (1+sum(reference >= gains[0, j-1]-TOL))/1000
        sub = {f: np.mean(forms[f], axis=0)[j] if forms[f] else float("nan") for f in FORMS}
        hit = avg[0, j] >= .60-TOL and gains[0, j-1] > TOL and p <= .05 and sub["cheky"] > .5+TOL
        results.append(dict(feature=k, baseline=avg[0, 0], accuracy=avg[0, j], gain=gains[0, j-1],
                            p=p, **sub, hit=int(hit)))
    return results


def fit(sites, y, panels, label):
    info = sizes(sites, panels)
    if not all(panels):
        return [dict(name=label, **info, feature=k, hit=0) for k in FEATURES], None
    scores = predict(sites, panels[0], y)
    return [dict(name=label, **info, **row) for row in compare(sites, y, panels[1], scores)], scores


def write(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w") as stream:
        table = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
        table.writeheader()
        table.writerows(rows)
