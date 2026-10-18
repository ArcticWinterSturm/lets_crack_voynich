import sys
import json
import random
import itertools
from pathlib import Path
from collections import Counter

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import seam_constraints as sc  # noqa: E402


def small_table() -> Counter:
    rng = random.Random(3)
    letters = "abcdefg"
    return Counter({(a, b): rng.randint(0, 40) + (60 if a == b else 0) for a in letters for b in letters})


def test_bounds_hold_for_every_pair_of_letter_sets():
    table = small_table()
    bounds = sc.Bounds.of(table, "toy", "letter")
    rows = sorted({a for a, _ in table})
    total = sum(table.values())
    share_r = {a: sum(v for (x, _), v in table.items() if x == a) / total for a in rows}
    share_c = {b: sum(v for (_, y), v in table.items() if y == b) / total for b in rows}
    for k in range(1, len(rows)):
        for ys in itertools.combinations(rows, k):
            for m in range(1, len(rows)):
                for zs in itertools.combinations(rows, m):
                    x, z = sum(share_r[a] for a in ys), sum(share_c[b] for b in zs)
                    joint = sum(table[a, b] for a in ys for b in zs) / total
                    lift = joint / (x * z)
                    assert bounds.lmin_at(x, z) <= lift + 1e-9
                    assert bounds.lmax_at(x, z) >= lift - 1e-9


def test_share_low_is_below_the_share_and_grows_with_it():
    lows = [sc.share_low(k, 10) for k in range(11)]
    assert all(low <= k / 10 for k, low in enumerate(lows))
    assert lows == sorted(lows)
    assert sc.share_low(0, 10) == 0.0


def text_of(pairs_per_line: list[list[tuple[str, str]]]) -> list[sc.Page]:
    pages = []
    for p in range(8):
        page = sc.Page(f"p{p}", [])
        for line in pairs_per_line[p::8]:
            page.add_line(line)
        pages.append(page)
    return pages


def random_lines(rng: random.Random, seam: bool) -> list[list[tuple[str, str]]]:
    lines = []
    for _ in range(400):
        words = []
        for _ in range(8):
            end = rng.choice("yyln")
            start = rng.choice("oadk")
            if seam and words and words[-1][-1] == "y":
                start = rng.choice("odk")
            words.append((start, end))
        lines.append(words)
    return lines


def test_the_finished_checkpoint_goes_into_the_store_too(tmp_path, monkeypatch):
    class Store:
        host = "here"
        pushed = {}

        def inflight_record(self, job):
            return None

        def put_checkpoint_bytes(self, job, data):
            self.pushed[job] = data

    store = Store()
    monkeypatch.setattr(sc.lamac, "_REMOTE", store)
    path = tmp_path / "checkpoints" / "seamc_B_qkeep_rskeep_latin_all.json"
    record = {"finished": True, "families": {"text latin word": {"careful": ["-y>a"]}}, "controls": {"text latin word": True}}
    sc.save(path, record)
    assert json.loads(path.read_text()) == record
    assert json.loads(store.pushed["seamc_B_qkeep_rskeep_latin_all"]) == record


def test_queue_names_the_job_by_form_variant_languages_and_cuts():
    import lamac_queue

    line = "seam_constraints: --form A --rs merge --languages ofr latin --cuts careful".split()
    assert lamac_queue.job_name(line) == "seamc_A_qstrip_rsmerge_ofr-latin_careful"
    assert lamac_queue.job_name("seam_constraints: --languages me".split()) == "seamc_B_qstrip_rskeep_me_all"
    assert lamac_queue.SCRIPTS["seam_constraints:"] == "seam_constraints.py"


def test_a_planted_seam_is_cut_and_a_random_text_is_not():
    rng = random.Random(5)
    bounds = sc.Bounds.of(Counter({(a, b): 10 for a in "abcdef" for b in "abcdef"}), "flat", "letter")
    cells = [sc.Cell("y", "a", "avoid")]
    planted = sc.judge(text_of(random_lines(rng, True)), cells, bounds, "line", np.random.default_rng(1))
    free = sc.judge(text_of(random_lines(rng, False)), cells, bounds, "line", np.random.default_rng(1))
    assert planted.cutting == [0]
    assert free.cutting == []
