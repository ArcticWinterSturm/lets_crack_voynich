import json
import random

import sieve_axes as sx
import sieve_grammar as sg
import sieve_pool
import sieve_targets as st

KEPT = ["M2", "M3a", "M3y", "M4", "M6", "M7", "M8", "M9e", "M9a", "M11", "M13", "M14b", "M15", "M27h", "M27x", "M28"]
PROGRAMS = [sx.program_at(p, (2,)) for p in (5, 40, 77, 130, 181)]


def text(seed, pages=6, lines=11, words=7):
    program = PROGRAMS[seed % len(PROGRAMS)]
    core = sx.Core(program, "word", 1 + seed % 5, "any")
    device = sieve_pool.device_of(program)
    shape = [[words + (i + j) % 3 for i in range(lines)] for j in range(pages)]
    out = []
    for kind, value in sx.walk(device, core, sx.Scribe(), "latin", random.Random(seed), shape, 0.3, 0.04, clean=False):
        if kind == "word":
            out.append(value)
    it = iter(out)
    return [[[next(it) for _ in range(n)] for n in page] for page in shape]


def test_lazy_gives_the_values_and_leaves_the_rng_of_a_full_measure_in_any_order():
    for seed in range(8):
        pages = text(seed, pages=3 if seed % 2 else 6)
        only = set(KEPT) | {"M1"} if seed % 3 else {"M1", "M2", "M9a", "M14", "M27h", "M16"}
        ref = random.Random(seed)
        full = st.measures(pages, ref, only)
        rng = random.Random(seed)
        lazy = st.Lazy(pages, rng, only)
        asked = sorted(only)
        random.Random(seed).shuffle(asked)
        for c in asked[: 1 + seed % len(asked)]:
            v = lazy.value(c)
            assert v == full[c] or (v != v and full[c] != full[c]), c
        lazy.finish()
        assert rng.getstate() == ref.getstate()
        for c in asked:
            v = lazy.value(c)
            assert v == full[c] or (v != v and full[c] != full[c]), c


def floors23_m1_before(device, core, scribe, hand, kept, rng, marks=()):
    """sieve_pool.floors23_m1 as of 558c4ffa (every condition measured in every text): the reference."""
    band = sx.bands()[hand]
    want = set(kept) | {"M1"}
    order = list(sg.LANGUAGES)
    rng.shuffle(order)
    fails_every = None
    cut_fails = None
    cut_at = None
    cut_mk = {}
    mk = {c: [0, 0] for c in marks}
    texts = 0
    passed_at = None
    m1 = False

    def result(passed, at=None):
        r = {"passed": True, "texts": texts, "at": at, "m1": m1} if passed else {"passed": False, "texts": texts, "fails": sorted(fails_every or ())}
        if marks:
            r["mk"] = mk
            r["cut"] = {"passed": True, "at": cut_at, "m1": m1, "mk": cut_mk} if cut_at else {"passed": False, "fails": sorted(cut_fails or ())}
        return r

    for group in order:
        key_seed = rng.randrange(2**31)
        for f in sx.AXIS_F:
            pages, _ = sx.generate(device, core, scribe, group, f, random.Random(key_seed), hand)
            values = st.measures(pages, rng, want if passed_at is None else {"M1"})
            texts += 1
            m1 = m1 or sg.inside(values["M1"], *band["M1"])
            if passed_at is None:
                fails = {c for c in kept if not sg.inside(values[c], *band[c])}
                fails_every = fails if fails_every is None else fails_every & fails
                if not fails:
                    passed_at = f"{group} F {f}"
                if marks:
                    for c in marks:
                        mk[c][0] += c not in fails
                        mk[c][1] += 1
                    if cut_at is None:
                        cf = fails - set(marks)
                        cut_fails = cf if cut_fails is None else cut_fails & cf
                        if not cf:
                            cut_at = f"{group} F {f}"
                            cut_mk = {c: [round(values[c], 4), c not in fails] for c in marks}
            if passed_at is not None and m1:
                return result(True, passed_at)
    return result(passed_at is not None, passed_at)


def test_floors23_stopping_at_the_first_failure_is_the_full_scan_bit_for_bit(monkeypatch):
    shape = [[7, 8, 6, 7, 8, 7, 6, 8], [8, 7, 7, 6, 8, 7, 7, 8]]
    for h in sx.HANDS:
        monkeypatch.setitem(sx._SHAPES, h, shape)
    monkeypatch.setattr(sieve_pool.sg, "LANGUAGES", ("latin", "castilian", "enhg"))
    monkeypatch.setattr(sieve_pool.sx, "AXIS_F", (0.14, 0.32, 0.5))
    calib = [st.measures(sx.generate(sieve_pool.device_of(p), sx.Core(p, "word", 3), sx.Scribe(), "latin", 0.3, random.Random(i), "1")[0], random.Random(i), set(KEPT) | {"M1"}) for i, p in enumerate(PROGRAMS * 4)]

    def band(c, lo_q, hi_q):
        vals = sorted(v[c] for v in calib if v[c] == v[c])
        return (vals[int(lo_q * (len(vals) - 1))], vals[int(hi_q * (len(vals) - 1))]) if vals else (None, None)

    bands = {h: {c: band(c, 0.08 * (int(h) - 1) / 2, 1.0) for c in KEPT + ["M1"]} for h in sx.HANDS}
    bands["2"]["M11"] = band("M11", 0.0, 0.3)
    monkeypatch.setattr(sieve_pool.sx, "bands", lambda readings=None: bands)
    outcomes = set()
    for j, program in enumerate(PROGRAMS * 2):
        core = sx.Core(program, ("word", "letter", "prevword")[j % 3], 1 + j % 7, ("any", "one")[j % 2])
        device = sieve_pool.device_of(program)
        old, new = random.Random(j), random.Random(j)
        for hand in sx.HANDS:
            marks = ["M11"] if hand == "2" else []
            for scribe in sieve_pool.scribes_for(j, 2):
                a = floors23_m1_before(device, core, scribe, hand, KEPT, old, marks)
                b = sieve_pool.floors23_m1(device, core, scribe, hand, KEPT, new, marks)
                assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
                outcomes.add((a["passed"], bool(a.get("fails")), a.get("cut", {}).get("passed")))
        assert old.getstate() == new.getstate()
    assert {o[0] for o in outcomes} == {True, False} and (False, True, None) in outcomes
