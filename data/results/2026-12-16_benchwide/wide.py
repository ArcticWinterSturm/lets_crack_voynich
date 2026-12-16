"""I546. Interior single-gallows cells and a shared four-statistic reference."""
from collections import Counter

import numpy as np
import paired
from choice import FEATURES, TOL, layout, predict

NAMES = ("position", *FEATURES)


def split_gallows(word):
    parts = paired.TOK.findall(word)
    assert "".join(parts) == word
    signs = [g for g in parts if g in paired.GALLOWS]
    if len(signs) != 1:
        return None
    sign = signs[0]
    marked = sign in paired.FORMS
    letter = sign[1] if marked else sign
    return word.replace(sign, letter), letter, int(marked)


def sample(rows, field="real"):
    """Build cells before reading history. No assignment can alter an input."""
    sites, segments = [], []
    for row in rows:
        if row["page"] in ("f57v", "f66r") or "qokeeody qokeody qokeody qokar" in row["real"]:
            continue
        words = row[field].split()
        cuts = set() if row["breaks"] == "-" else set(map(int, row["breaks"].split(",")))
        for i, word in enumerate(words):
            if i == 0 or i-1 in cuts:
                segments.append([])
            index = None
            split = split_gallows(word)
            if split and segments[-1] and i < len(words)-1 and i not in cuts:
                form, letter, mark = split
                index = len(sites)
                pos = i/(len(words)-1)
                sites.append({"page": row["page"], "line": row["line"], "index": i+1, "panel": int(row["odd"]),
                              "form": form, "letter": letter, "mark": mark, "pos": pos, "pos2": pos**2,
                              "start": int(row["start"]), "end": int(row["end"]), "actual": word,
                              "before": words[i-1], "text": row[field]})
            segments[-1].append((index, word))
    _, full = layout(sites)
    mixed = {i for cells in full for group in cells for i in group}
    for segment in segments:
        count = 0
        last = []
        for i, word in segment:
            if i in mixed:
                previous = next((g for g in reversed(last) if g in paired.GALLOWS), None)
                kind = "none" if previous is None else ("bench" if previous in paired.FORMS else "bare")
                sites[i].update(ending=last[-1], previous=kind, quarter=count % 4)
                word = sites[i]["form"]
            last = paired.TOK.findall(word)
            count += sum(g in paired.GALLOWS for g in last)
    kept = [site for i, site in enumerate(sites) if i in mixed]
    y, panels = layout(kept)
    return kept, y, panels


def sizes(sites, panels):
    info = {}
    enough = True
    for p, cells in enumerate(panels):
        pages = {sites[g[0]]["page"] for g in cells}
        counts = Counter(sites[i]["letter"] for g in cells for i in g)
        info[f"pages{p}"] = len(pages)
        info[f"cells{p}"] = len(cells)
        info[f"slots{p}"] = sum(counts.values())
        for letter in "ktpf":
            info[f"{letter}{p}"] = counts[letter]
        enough &= len(pages) >= 4 and len(cells) >= 10
    return {**info, "enough": int(enough)}


def test_ranks(sites, y, panels):
    """Fixed training fits. Permute the assigned labels within each test cell."""
    scores = predict(sites, panels[0], y)
    rng = np.random.default_rng(54699)
    pooled, letters = [], []
    for g in panels[1]:
        m = int(sum(y[g]))
        draws = np.zeros((1000, len(g)))
        draws[0] = y[g]
        positions = rng.random((999, len(g))).argsort(axis=1)[:, :m]
        draws[np.arange(1, 1000)[:, None], positions] = 1
        delta = scores[g, None, :]-scores[None, g, :]
        ranks = ((delta > TOL)+0.5*(abs(delta) <= TOL)).sum(axis=1)
        acc = (draws@ranks - m*m/2)/(m*(len(g)-m))
        direct = np.array([scores[a]-scores[b] for a in g for b in g if y[a] and not y[b]])
        assert np.allclose(acc[0], ((direct > TOL)+0.5*(abs(direct) <= TOL)).mean(axis=0))
        assert np.all((acc >= 0) & (acc <= 1))
        pooled.append(acc)
        letters.append(sites[g[0]]["letter"])
    avg = np.mean(pooled, axis=0)
    contrasts = np.column_stack((avg[:, 0]-.5, avg[:, 1:]-avg[:, :1]))
    reference = contrasts[1:].max(axis=1)
    results = []
    for j, name in enumerate(NAMES):
        gap = float(contrasts[0, j])
        accuracy = float(avg[0, j])
        p = (1+int(sum(reference >= gap-TOL)))/1000
        result = {"test": name, "accuracy": accuracy, "contrast": gap, "p": p,
                  "hit": int(accuracy >= .60-TOL and gap > TOL and p <= .05)}
        for letter in "ktpf":
            subset = [acc[0, j] for tag, acc in zip(letters, pooled, strict=True) if tag == letter]
            result["accuracy_"+letter] = float(np.mean(subset)) if subset else "-"
        results.append(result)
    return results, scores
