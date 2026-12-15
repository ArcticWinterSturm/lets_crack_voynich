"""Audit the I97/I98 thresholds. Try modern canonical units and two 17-letter folds."""

from collections import defaultdict
from pathlib import Path
import random
import re
from box.sources import wheel
from box.battery import decrypt, models
from box.plaintext import latin17, folded17
from f66r_column_latin import Search
from f66r_column_languages import lexicon_of
from f57v_centre_languages import CENTRE, READINGS
import f66r_wheel_languages as old


def units(item):
    assert all(len(u) == len(u[0]) == 1 for u in item.units)
    return tuple(u[0][0] for u in item.units)


def audit():
    centre = next(Path("results/2026-10-12_f57v_centre_languages").glob("*_run.txt")).read_text()
    assert centre.count("ani 6 z 8") == 60 and "seříznuto" not in centre
    print("I97 archive: 60 failures at six of eight")
    logs = list(Path("results").glob("2026-10-12_f66r_wheel_languages*/*run.txt"))
    lines = [
        line for p in logs for line in p.read_text().splitlines() if re.match(r"^ +prstenec (3 |4 )", line)
    ]
    assert len(lines) == 74 and all("ani 14 z 17" in line and "seříznuto" not in line for line in lines)
    print("I98 archive: 74 failures at fourteen of seventeen")
    for name, n in zip(("latin", "italianmed", "italian", "castilian"), (20270, 6764, 22860, 51439)):
        lex = lexicon_of(name)
        assert len(lex) == n
        count = 0
        if name != "castilian":
            for reader in READINGS.values():
                s = old.ReadSearch(lex, reader)
                _, maps, cut = s.best(CENTRE, count_cap=50, max_skips=2)
                assert not maps and not cut and s.completed == 2
                count += 1
        for reader in old.READINGS.values():
            s = old.ReadSearch(lex, reader)
            for seq in (old.RING3, old.RING4_CENTRE):
                _, maps, cut = s.best(seq, max_skips=3)
                assert not maps and not cut and s.completed == 3
                count += 1
        print(name, n, "forms, negative reruns without cutoff", count, flush=True)


def modern():
    items = {i.text: units(i) for i in wheel.centre()}
    assert set(items) == set(CENTRE) | {"okear"}
    raw = models.latin().forms
    print("Battery Latin forms", len(raw))
    for w, u in items.items():
        print(w, " ".join(u), decrypt.dictionary().patterns.get(decrypt.isomorph(u), 0))
    rng = random.Random(532)
    print("lexicon fold forms items symbols hits_required key_found cutoff positives_out_of_10 subset")
    for name in ["battery", "latin", "italianmed", "italian"]:
        lex = raw if name == "battery" else lexicon_of(name)
        for scheme in [latin17, folded17]:
            folded = sorted({tuple(map(int, scheme.fold(w))) for w in lex})
            search = Search(folded)
            bylen = defaultdict(list)
            for w in folded:
                bylen[len(w)].append(w)
            for group in [CENTRE, list(items), [w for w in items if w != "aralarar"]]:
                words = [items[w] for w in group]
                letters = sorted({x for w in words for x in w})
                assert len(letters) <= 17
                _, found, cut = search.best(words, max_skips=2, signs_given=True)
                positives = 0
                for _ in range(10):
                    key = list(range(17))
                    rng.shuffle(key)
                    plant = [tuple(key[c] for c in rng.choice(bylen[len(w)])) for w in words]
                    _, solved, _ = search.best(plant, max_skips=2, signs_given=True)
                    positives += int(bool(solved))
                print(
                    name,
                    scheme.__name__.split(".")[-1],
                    len(folded),
                    len(group),
                    len(letters),
                    len(group) - 2,
                    int(bool(found)),
                    int(cut),
                    positives,
                    "legacy8" if group == CENTRE else ("nine" if len(group) == 9 else "omit_uncertain"),
                    flush=True,
                )


if __name__ == "__main__":
    audit()
    modern()
