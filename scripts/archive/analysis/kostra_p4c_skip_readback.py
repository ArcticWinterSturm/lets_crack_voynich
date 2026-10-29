"""
The kostra_p4c read-back with a turn skipped by rule, not by mistake (RemoteFox, 23 Oct 2026): the inscription of
f66r composes on k2c34copy4proj_above reach next (turn char, merged) only with one slipped turn; a rule plus one
skip need not be a scribe's error, it may be the algorithm: the turn left out (or made twice, or off by one place)
once every N letters, or at a word boundary. The read-back of kostra_p4c_readback.py ran without any skip.

Question  (1) does a periodic skip (or a skip at a word boundary) compose the inscription with 0 errors of the
          scribe, i.e. does the rule explain the slip? (2) with that rule, do the true configurations (manuscript's
          table, their inscription keys) read f66r, f58r, f49v, f85r1, f85r2 better than configurations composing
          with a null table, than random keys, and than the same keys without the skip?
Schedules period N (2..12 letters): before every letter j >= 1 with (c0 + j) % N == 0 the setting moves by the
          shift (+-1 place, or +-step = a turn made twice / left out; kostra_inscription_subst.slips); the phase c0
          is free per line in the decryption (state of the dynamic program; a counter running through the page
          gives an unknown phase at every line start, as the start setting is unknown). word k (1..3): before the
          first letter of every k-th word (phase free per line). On the inscription the word is the Latin word of
          the dictated reading (boundaries known) or the cipher word; in the decryption only the cipher word is
          seen: the shift applies to the letter whose piece starts right at a cipher word boundary (a piece across
          a boundary takes no skip; in mode merged pieces may cross).
Decrypt   as kostra_p4c_readback.decrypt_line (best cut maximizing read letters; `?` a piece of an unkeyed item,
          `!` a unit no piece covers, `_` a silent letter; line start free), the state extended by the phase.
Measures  read share, Latin LM bits over runs >= 3 against the key's letters permuted (z), and word_link (the
          decrypted words: read letters of a cipher word, empty -> a break of the line) with null="seam": the raw
          excess of word / inner / core and the predictability; class against the band of period languages of the
          shape of the first true arm (computed once). The z of word_link divides by the null's sd with no floor
          (word_link.Link.z): the class uses it, so read the raw excess and compare the arms.
Arms      true: one configuration per step (char53 pf asis rs asis, char42 / char4 pf asis rs merge; the other
          pf / rs variants give the same key and nearly the same cut), their keys from the inscription; null: the
          first configurations of kostra_p4c_readback's null pick (Random(66)), their keys searched again; random:
          random items of the key's size on the true configurations; every arm with every schedule and without.
Control   Latin of the held-out part enciphered by the first true configuration with a periodic skip (known N,
          shift, phase per line) and a word skip, scribe's errors as kostra_p4c_readback.plant; decrypted with the
          full key and the right schedule, the full key without skip, a wrong N, the inscription's key and random
          keys. Must read above random keys (LM z, word_link excess) or the device is blind for this too. Also the
          ambiguity of the true cut: how many keyed items write the planted piece at its setting.
Merged    pf / rs folded per configuration (kostra.fold_of); words with every canonical reading (fp.read_word).
Limits    one pf / rs variant per step; the cipher word stands in for the Latin word in the decryption.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Randomness: the control draws its plants, measures and random keys from streams of their own (page_seed); a probe
arm from its own seed by name, as before.
Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_skip_readback.py --section inscription > kostra_p4c_skip_readback_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_skip_readback.py --section control > kostra_p4c_skip_readback_control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_skip_readback.py --section probe >> kostra_p4c_skip_readback_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import page_seed  # noqa: E402
import kostra  # noqa: E402
import word_link as wl  # noqa: E402
import fingerprints as fp  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_p4c_readback as rb  # noqa: E402
import kostra_inscription_subst as ks  # noqa: E402
import kostra_inscription_variants as kv  # noqa: E402
from language_model import Language  # noqa: E402

PERIODS = range(2, 13)
WORD_EVERY = (1, 2, 3)
INSCRIPTION_CAP = 200
PERMUTATIONS = 20
RANDOM_PER_TRUE = 1
NULL_ARMS = 2
WL_VARIANTS = ("word", "inner", "core", "predict")
WL_DRAWS = 20
CONTROL_PERIOD = 7
CONTROL_WORD_EVERY = 2
CONTROL_RANDOM = 5
WORKERS = 2
NEG = rb.NEG


def main() -> None:
    corpus.reading_from_argv()
    p = argparse.ArgumentParser()
    p.add_argument("--section", choices=("inscription", "control", "probe"), required=True)
    args = p.parse_args()
    true_cfgs, null_cfgs = rb.load_hits()
    started = time.time()
    if args.section == "inscription":
        inscription(true_cfgs, null_cfgs)
    elif args.section == "control":
        control(true_cfgs)
    else:
        probe(true_cfgs, null_cfgs)
    print(f"\n   elapsed {(time.time() - started) / 60:.1f} min", flush=True)


def inscription(true_cfgs: list[rb.Config], null_cfgs: list[rb.Config]) -> None:
    """Section 1: which schedules compose the inscription with 0 errors, true configurations and null picks."""
    print("== kostra_p4c skip read-back, 1. the inscription under a skip by rule (0 errors of the scribe)")
    print(f"   schedules: period N {PERIODS.start}..{PERIODS.stop - 1} x every phase x shift (+-1, +-step); latin word / cipher word every k {WORD_EVERY} x phase x shift")
    print("   per configuration: the schedules composing (keys found, up to the cap), and whether the key of the slip solution is among them")
    null_pick = random.Random(rb.SEED).sample(null_cfgs, len(true_cfgs))
    for label, cfgs in (("manuscript's table", true_cfgs), ("null table (kostra_p4c_readback's pick)", null_pick)):
        print(f"\n-- {label}")
        total = Counter()
        for cfg in cfgs:
            ws = rb.Wheelset(cfg.pf, cfg.rs)
            partners = ws.partners(cfg.table)
            pats = cfg.patterns or tuple(sorted({"".join(k) for k in kv.patterns("main") if len(set("".join(k))) <= len(ws.device.always)}))
            slip_keys = {tuple(sorted(s.key.items())) for pat in pats[:1] for s in rb.solve(ws, partners, cfg.step, pat, rb.ERRORS)} if cfg.table < 0 else set()
            found = []
            for sched in inscription_schedules(cfg.step, ws.device.n_settings):
                sols = [s for pat in pats for s in compose_keys(ws, partners, cfg.step, pat, sched)]
                if sols:
                    same = sum(tuple(sorted(s["key"].items())) in slip_keys for s in sols)
                    found.append((sched, sols, same))
            kinds = Counter(s.kind for s, _, _ in found)
            total.update(kinds)
            print(f"   {cfg.name}: composing schedules {len(found)} ({', '.join(f'{k} {v}' for k, v in sorted(kinds.items())) or 'none'})")
            for sched, sols, same in found:
                s = sols[0]
                print(f"      {sched.name}: {len(sols)}{'+' if len(sols) >= INSCRIPTION_CAP else ''} solutions, {same} with a slip key; e.g. start {s['s0']} phase {s['phase']} pattern {s['pattern']} pieces {' '.join(f'{c}@{st}:{chr(46).join(pc)}' for c, st, pc in s['pieces'])}")
        print(f"   total composing (configuration x schedule): {dict(total)}")


def inscription_schedules(step: int, n: int) -> list[Schedule]:
    out = [Schedule("period", N, d, step) for N in PERIODS for d in shifts(step, n)]
    out += [Schedule(kind, k, d, step) for kind in ("latin", "cipher") for k in WORD_EVERY for d in shifts(step, n)]
    return out


def shifts(step: int, n: int) -> tuple[int, ...]:
    """+1, -1, +step, -step as signed offsets (distinct mod n; kostra_inscription_subst.slips)."""
    out, seen = [], set()
    for d in (1, -1, step, -step):
        if d % n and d % n not in seen:
            seen.add(d % n)
            out.append(d)
    assert seen == set(ks.slips(replace(rb.BASE, step=step), n)), (seen, ks.slips(replace(rb.BASE, step=step), n))
    return tuple(out)


_FITS: dict = {}


def compose_keys(ws: rb.Wheelset, partners, step: int, pattern: str, sched: Schedule) -> list[dict]:
    """Every key (up to INSCRIPTION_CAP) under which the pattern writes a target with the schedule, 0 errors."""
    dev = ws.device
    n = dev.n_settings
    latin = latin_starts(pattern)
    out: list[dict] = []
    seen: set = set()
    for target_word, plain_words in zip(ws.targets, ki.TARGETS.values()):
        cipher = cipher_starts(plain_words, ws.fold)
        for target in fp.alternatives(target_word[0]):
            fits = fits_of(ws, partners, target)
            for phase in range(sched.phases):

                def extra(j: int, p: int) -> int:
                    if j == 0:
                        return 0
                    if sched.kind == "period":
                        return sched.shift if (phase + j) % sched.every == 0 else 0
                    if sched.kind == "latin":
                        g = latin.get(j)
                    else:
                        g = cipher.get(p)
                    return sched.shift if g is not None and (g - phase) % sched.every == 0 else 0

                for s0 in range(n):
                    memo: dict = {}

                    def can(j: int, p: int, off: int) -> bool:
                        st = (j, p, off)
                        if st not in memo:
                            if j == len(pattern):
                                memo[st] = p == len(target)
                            else:
                                o = off + extra(j, p)
                                s = (s0 + j * step + o) % n
                                memo[st] = any(can(j + 1, p + len(pc), o) for _, pc in fits[s][p])
                        return memo[st]

                    if not can(0, 0, 0):
                        continue

                    def go(j: int, p: int, off: int, key: dict, items: frozenset, pieces: list) -> None:
                        if len(out) >= INSCRIPTION_CAP or not can(j, p, off):
                            return
                        if j == len(pattern):
                            sig = (s0, phase, "".join(target), tuple(sorted(key.items())))
                            if sig not in seen:
                                seen.add(sig)
                                out.append({"s0": s0, "phase": phase, "pattern": pattern, "key": dict(key), "pieces": tuple(pieces)})
                            return
                        o = off + extra(j, p)
                        s = (s0 + j * step + o) % n
                        letter = pattern[j]
                        for item, piece in fits[s][p]:
                            if key.get(letter, item) == item and (letter in key or item not in items):
                                go(j + 1, p + len(piece), o, key | {letter: item}, items | {item}, pieces + [(letter, s, piece)])

                    go(0, 0, 0, {}, frozenset(), [])
    return out


def fits_of(ws: rb.Wheelset, partners, target: tuple) -> list[list[list[tuple]]]:
    """Per setting and target position: (item, piece) of every piece that fits there up to the table."""
    key = (id(ws), id(partners), target)
    if key not in _FITS:
        dev = ws.device
        fits = [[[] for _ in range(len(target) + 1)] for _ in range(dev.n_settings)]
        for s in range(dev.n_settings):
            for item, pieces in enumerate(dev.readings[s]):
                for piece in pieces or ():
                    for p in range(len(target)):
                        if rb.match(piece, target, p, partners) is not None:
                            fits[s][p].append((item, piece))
        _FITS[key] = fits
    return _FITS[key]


def latin_starts(pattern: str) -> dict[int, int]:
    """Letter index -> index of the Latin word it starts (>= 1), from the pattern's word groups."""
    groups = next(k for k in kv.patterns("main") if "".join(k) == pattern)
    out, at = {}, 0
    for g, w in enumerate(groups):
        if g:
            out[at] = g
        at += len(w)
    return out


def cipher_starts(plain_words: tuple[str, ...], fold: dict[str, str]) -> dict[int, int]:
    """Unit position in the merged target -> index of the cipher word it starts (>= 1)."""
    words = [ki.target_words((w,), fold)[0] for w in plain_words]
    out, at = {}, 0
    for g, w in enumerate(words):
        if g:
            out[at] = g
        at += len(fp.alternatives(w[0])[0])
    return out


def control(true_cfgs: list[rb.Config]) -> None:
    """Section control: planted Latin with a skip by rule, decrypted with the right and wrong schedules and keys."""
    lang = Language("latin")
    cfg = true_cfgs[0]
    ws = rb.Wheelset(cfg.pf, cfg.rs)
    pages = rb.page_lines(ws.fold)
    sol = first_solution(ws, cfg)
    rd = rb.readings_of(sol.pattern, sol.key)
    print(f"== kostra_p4c skip read-back, control: planted Latin enciphered by {cfg.name} with a skip by rule")
    print(f"   key of the inscription: {''.join(rd[0][i] for i in sorted(sol.key.values()))} on items {sorted(sol.key.values())}")
    print("   prediction (before the run): fails as without skip (kostra_p4c_readback section 5: full key z +0.61, random keys read as much) - the device's pieces are ambiguous")
    for planted in (Schedule("period", CONTROL_PERIOD, -cfg.step, cfg.step), Schedule("word", CONTROL_WORD_EVERY, -cfg.step, cfg.step)):
        text, key, errs, sample, ambiguity = plant(ws, cfg, sol, rd, pages, lang, planted, page_seed.rng(rb.SEED, "five", "plant", planted.name))
        print(f"\n-- plant with {planted.name} (phase random per line)")
        print(f"   plain: {sample} ...")
        print(f"   errors of the scribe: {dict(errs)}; letters {len(key)}")
        print(f"   ambiguity of the true cut: {ambiguity}")
        arm = SkipArm(ws, cfg, text)
        full = {i: c for c, i in key.items()}
        band = None
        wrong = Schedule(planted.kind, planted.every + 1, planted.shift, cfg.step)
        decoders = [("full key, right schedule", full, planted), ("full key, no skip", full, NONE), ("full key, wrong every", full, wrong), ("inscription key, right schedule", rd[0], planted)]
        rows = {}
        for label, letters, sched in decoders:
            dec = arm.decrypt(frozenset(letters), sched)
            if band is None:
                band = wl.language_band(wl_lines(dec, letters), seed=1)
            st = measure(dec, [letters], lang, page_seed.rng(rb.SEED, "five", "control measure", planted.name, label), band)
            rows[label] = st
            print(f"   {label} [{sched.name}]: {fmt(st)}")
            if label.startswith("full key, right"):
                for page in rb.PAGES[:2]:
                    for i in range(2):
                        print(f"      {page} {i + 1}: {' '.join(rb.render(dec[page][i], letters))}")
        rand = []
        for r in range(CONTROL_RANDOM):
            items = page_seed.rng(rb.SEED, "five", "control random key", planted.name, r).sample(ws.device.writing, len(full))
            rl = dict(zip(items, full.values()))
            rand.append(measure(arm.decrypt(frozenset(rl), planted), [rl], lang, page_seed.rng(rb.SEED, "five", "control random key measure", planted.name, r), band))
        print(f"   random keys of {len(full)} items, right schedule (n {len(rand)}): {fmt_mean(rand)}")
        right = rows["full key, right schedule"]
        passed = right["z"] > max(r["z"] for r in rand) + 2 and right["wl"]["word"] > max(r["wl"]["word"] for r in rand)
        print(f"   control {'PASSED' if passed else 'FAILED'}: full key LM z {right['z']:+.2f} vs random max {max(r['z'] for r in rand):+.2f}; wl word excess {right['wl']['word']:+.4f} vs random max {max(r['wl']['word'] for r in rand):+.4f}; read {right['read']:.3f} vs random {statistics.mean(r['read'] for r in rand):.3f}")


def first_solution(ws: rb.Wheelset, cfg: rb.Config) -> rb.Solution:
    partners = ws.partners(cfg.table)
    pats = cfg.patterns or tuple(sorted({"".join(k) for k in kv.patterns("main") if len(set("".join(k))) <= len(ws.device.always)}))
    for pat in pats:
        sols = rb.solve(ws, partners, cfg.step, pat, rb.ERRORS)
        if sols:
            return sols[0]
    raise ValueError(f"{cfg.name}: no key at <= {rb.ERRORS} error")


def plant(ws: rb.Wheelset, cfg: rb.Config, sol: rb.Solution, rd, pages, lang: Language, sched: Schedule, rng: random.Random):
    """kostra_p4c_readback.plant with the skip: one cipher word per Latin word, phase random per line."""
    dev = ws.device
    n = dev.n_settings
    partners = ws.true_partners
    text = [w for w in lang.held_out if w.isalpha()]
    start = rng.randrange(len(text) // 2)
    key = {rd[0][item]: item for item in sol.key.values()}
    free = [i for i in dev.writing if i not in key.values()]
    rng.shuffle(free)
    for c in sorted({c for w in text for c in w}):
        if c not in key:
            key[c] = free.pop()
    keyed = sorted(key.values())
    out, used, errors, at, amb = {}, [], Counter(), start, Counter()
    for page, lines in pages.items():
        out[page] = []
        for line in lines:
            s0, phase = rng.randrange(n), rng.randrange(sched.phases)
            j, off, cipher_line = 0, 0, []
            for g, _ in enumerate(line):
                word = text[at % len(text)]
                at += 1
                used.append(word)
                if sched.kind == "word" and len(cipher_line) and (len(cipher_line) - phase) % sched.every == 0:
                    off += sched.shift
                units = []
                for c in word:
                    if sched.kind == "period" and j and (phase + j) % sched.every == 0:
                        off += sched.shift
                    s = (s0 + j * cfg.step + off) % n
                    j += 1
                    piece = dev.tables[s][key[c]] or ()
                    if piece:
                        writers = [i for i in keyed if piece in (dev.readings[s][i] or ())]
                        amb["unique" if len(writers) == 1 else "shared"] += 1
                        amb["writers"] += len(writers)
                    r = rng.random()
                    if r < rb.ERROR_RATE / 3:
                        piece = rng.choice(sorted({p for p in dev.tables[s] if p and p != piece}))
                        errors["wrong piece"] += 1
                    elif r < 2 * rb.ERROR_RATE / 3:
                        piece = ()
                        errors["left out"] += 1
                    elif r < rb.ERROR_RATE and piece:
                        k = rng.randrange(len(piece))
                        piece = piece[:k] + (rng.choice(ws.alphabet),) + piece[k + 1 :]
                        errors["copied wrong"] += 1
                    if not dev.tables[s][key[c]]:
                        errors["silent letter"] += 1
                    for u in piece:
                        if u in partners and rng.random() < rb.REPLACE_PROB:
                            u = rng.choice(sorted(partners[u]))
                        units.append(u)
                if units:
                    cipher_line.append(tuple(units))
            if cipher_line:
                out[page].append(cipher_line)
    written = amb["unique"] + amb["shared"]
    ambiguity = f"{amb['unique'] / written:.3f} of written letters have one keyed writer of their piece at their setting, mean writers {amb['writers'] / written:.2f}"
    return out, key, errors, " ".join(used[:30]), ambiguity


def probe(true_cfgs: list[rb.Config], null_cfgs: list[rb.Config]) -> None:
    """Sections 2-3: every arm with every schedule; per arm a line per schedule, then the table arm kind x schedule."""
    rng = random.Random(rb.SEED)
    null_pick = rng.sample(null_cfgs, len(true_cfgs))
    by_step = {}
    for c in true_cfgs:
        by_step.setdefault(c.step, c)
    trues = list(by_step.values())
    nulls = null_pick[:NULL_ARMS]
    jobs = [("true", c, 0) for c in trues] + [("null", c, 0) for c in nulls] + [("random", c, r + 1) for c in trues for r in range(RANDOM_PER_TRUE)]
    print("\n== 2. decrypting the five pages with a skip by rule")
    print(f"   arms: true {', '.join(c.name for c in trues)}; null {', '.join(c.name for c in nulls)}; random keys {RANDOM_PER_TRUE} per true configuration")
    print(f"   schedules per arm: none, period N {PERIODS.start}..{PERIODS.stop - 1} x shifts (+-1, +-step), word k {WORD_EVERY} x shifts; phase free per line")
    print(f"   LM permutations {PERMUTATIONS}; word_link null seam, {WL_DRAWS} draws; band of the first true arm without skip (once)")
    first = trues[0]
    ws = rb.Wheelset(first.pf, first.rs)
    arm = SkipArm(ws, first, rb.page_lines(ws.fold))
    sol = first_solution(ws, first)
    letters = rb.readings_of(sol.pattern, sol.key)[0]
    band = wl.language_band(wl_lines(arm.decrypt(frozenset(sol.key.values()), NONE), letters), seed=1)
    print("   band (raw low..high): " + ", ".join(f"{v} {band.raw_low[v]:+.4f}..{band.raw_high[v]:+.4f}" for v in WL_VARIANTS), flush=True)
    del arm
    with Pool(WORKERS) as pool:
        results = pool.starmap(run_arm, [(kind, cfg, r, band) for kind, cfg, r in jobs])
    rows = []
    for (kind, cfg, r), (lines, arm_rows) in zip(jobs, results):
        print(f"\n-- {kind} {cfg.name}{f' random key {r}' if r else ''}")
        for line in lines:
            print(line)
        rows += [(kind, sched, st) for sched, st in arm_rows]
    summary(rows)


def run_arm(kind: str, cfg: rb.Config, r: int, band) -> tuple[list[str], list[tuple]]:
    """One arm (configuration + key) through every schedule; printed lines and (schedule, stats) rows."""
    rng = random.Random(f"{cfg.name}/{r}")
    lang = Language("latin")
    ws = rb.Wheelset(cfg.pf, cfg.rs)
    arm = SkipArm(ws, cfg, rb.page_lines(ws.fold))
    sol = first_solution(ws, cfg)
    rd = rb.readings_of(sol.pattern, sol.key)
    keyed = frozenset(sol.key.values())
    if kind == "random":
        items = frozenset(rng.sample(ws.device.writing, len(keyed)))
        rd = [dict(zip(sorted(items), rd[0].values()))]
        keyed = items
    lines = [f"   key {''.join(rd[0][i] for i in sorted(keyed))} on items {sorted(keyed)}"]
    out = []
    best = None
    for sched in [NONE] + probe_schedules(cfg.step, ws.device.n_settings):
        dec = arm.decrypt(keyed, sched)
        st = measure(dec, rd, lang, rng, band)
        out.append((sched, st))
        lines.append(f"   {sched.name:18} {fmt(st)}")
        if best is None or st["z"] > best[1]["z"]:
            best = (sched, st, dec)
    sched, st, dec = best
    lines.append(f"   best by LM z: {sched.name}; lines:")
    for page in rb.PAGES:
        for i in range(min(2, len(dec[page]))):
            cipher = " ".join("".join(fp.alternatives(w)[0]) for w in arm.pages[page][i])
            lines.append(f"      {page} {i + 1}: {cipher}\n        -> {' '.join(rb.render(dec[page][i], rd[0]))}")
    return lines, out


def probe_schedules(step: int, n: int) -> list[Schedule]:
    return [Schedule("period", N, d, step) for N in PERIODS for d in shifts(step, n)] + [Schedule("word", k, d, step) for k in WORD_EVERY for d in shifts(step, n)]


def measure(dec: dict, readings: list[dict[int, str]], lang: Language, rng: random.Random, band) -> dict:
    st = rb.stats(dec, readings, lang, rng, PERMUTATIONS)
    lines = wl_lines(dec, readings[0])
    link = wl.word_link(lines, WL_VARIANTS, WL_DRAWS, rng.randrange(1 << 30), null="seam")
    st["wl"] = {v: (link[v].observed if v == "predict" else link[v].excess) for v in WL_VARIANTS}
    st["wl_class"] = wl.classify(link, wl.diversity(lines), band) if band is not None else "-"
    return st


def wl_lines(dec: dict, letters: dict[int, str]) -> list[list[str | None]]:
    """Decrypted words (read letters of a cipher word; an empty one breaks the line)."""
    out = []
    for lines in dec.values():
        for line in lines:
            words = ["".join(c for c in w if c.isalpha()) for w in rb.render(line, letters)]
            out.append([w or None for w in words])
    return out


def fmt(st: dict) -> str:
    w = st["wl"]
    return f"read {st['read']:.3f}  LM z {st['z']:+6.2f} ({st['bits']:.3f} b)  wl word {w['word']:+.4f} inner {w['inner']:+.4f} core {w['core']:+.4f} predict {w['predict']:.3f} {st['wl_class']}"


def fmt_mean(rows: list[dict]) -> str:
    m = lambda f: statistics.mean(f(r) for r in rows)  # noqa: E731
    return f"read {m(lambda r: r['read']):.3f}  LM z {m(lambda r: r['z']):+.2f} [max {max(r['z'] for r in rows):+.2f}]  wl word {m(lambda r: r['wl']['word']):+.4f} core {m(lambda r: r['wl']['core']):+.4f}  classes {dict(Counter(r['wl_class'] for r in rows))}"


def summary(rows: list[tuple]) -> None:
    """Table arm kind x schedule group (none, period N over shifts, word k over shifts): means and the best."""
    print("\n== 3. summary: arm kind x schedule (mean over arms and shifts; max LM z in brackets)")
    groups: dict = {}
    for kind, sched, st in rows:
        g = "none" if sched.kind == "none" else f"{sched.kind} {sched.every}"
        groups.setdefault((g, kind), []).append(st)
    order = ["none"] + [f"period {N}" for N in PERIODS] + [f"word {k}" for k in WORD_EVERY]
    print(f"   {'schedule':10} {'arm':7} {'n':>3}  read   LM z  [max]    wl word   wl core  classes")
    for g in order:
        for kind in ("true", "null", "random"):
            sts = groups.get((g, kind))
            if not sts:
                continue
            m = lambda f: statistics.mean(f(s) for s in sts)  # noqa: E731
            print(f"   {g:10} {kind:7} {len(sts):3}  {m(lambda s: s['read']):.3f} {m(lambda s: s['z']):+6.2f} [{max(s['z'] for s in sts):+6.2f}] {m(lambda s: s['wl']['word']):+.4f}  {m(lambda s: s['wl']['core']):+.4f}  {dict(Counter(s['wl_class'] for s in sts))}")
    true_skip = [st for kind, sched, st in rows if kind == "true" and sched.kind != "none"]
    other_skip = [st for kind, sched, st in rows if kind != "true" and sched.kind != "none"]
    if true_skip and other_skip:
        print(f"   true arms with a skip: LM z max {max(s['z'] for s in true_skip):+.2f}, mean {statistics.mean(s['z'] for s in true_skip):+.2f}; null and random with a skip: max {max(s['z'] for s in other_skip):+.2f}, mean {statistics.mean(s['z'] for s in other_skip):+.2f}")


class SkipArm(rb.Arm):
    """kostra_p4c_readback.Arm whose decryption carries a skip schedule (phase in the state)."""

    def decrypt(self, keyed: frozenset[int], sched: Schedule = None) -> dict[str, list[list[tuple]]]:
        sched = sched or NONE
        n = self.ws.device.n_settings
        return {p: [decrypt_line(lat, e, keyed, self.cfg.step, n, self.silent_ok, sched) for lat, e in zip(self.lattices[p], self.edges[p])] for p in self.pages}


def decrypt_line(lat: rb.Lattice, e: dict, keyed: frozenset[int], step: int, n: int, silent_ok: np.ndarray, sched: Schedule) -> list[tuple]:
    """
    kostra_p4c_readback.decrypt_line over states (phase, setting): z = phase * n + setting.

    period: a letter moves the phase c -> c + 1 (mod N) and the setting by step, plus the shift when the new phase is 0.
    word: the phase stays; an edge ending at the boundary before word g (1 <= g < words) with (g - phase) % k == 0
    adds the shift to the next letter's setting. A silent letter takes the period's skip, never the word's.
    """
    M = sched.phases
    Z = M * n
    lo, hi = rb.key_masks(keyed)
    keymask = sum(1 << i for i in keyed)
    read = ((e["lo"] & lo) | (e["hi"] & hi)) != 0
    w = np.where(e["bang"], -rb.BANG_COST, read.astype(float))
    val = np.full((lat.n, Z), NEG)
    ptr = np.full((lat.n, Z), -1, dtype=np.int64)
    prev = np.zeros((lat.n, Z), dtype=np.int64)
    val[0] = 0.0
    zs = np.arange(Z)
    cz, sz = zs // n, zs % n
    if sched.kind == "period":
        c2 = (cz + 1) % M
        silent_to = c2 * n + (sz + step + sched.shift * (c2 == 0)) % n
    else:
        silent_to = cz * n + (sz + step) % n
    silent_from = np.empty(Z, dtype=np.int64)
    silent_from[silent_to] = zs
    silent_src_ok = silent_ok[sz]
    boundary_of = np.full(lat.n + 1, -1, dtype=np.int64)
    for g, b in enumerate(lat.boundary[1:-1], start=1):
        boundary_of[b] = g
    cs = np.arange(M)[:, None]
    for u in range(lat.n):
        for _ in range(rb.MAX_SILENT):
            cand = np.full(Z, NEG)
            cand[silent_to] = np.where(silent_src_ok, val[u] - rb.SILENT_COST, NEG)
            better = cand > val[u] + 1e-12
            if not better.any():
                break
            val[u][better] = cand[better]
            ptr[u][better] = -2
            prev[u][better] = silent_from[better]
        a, b = e["starts"][u], e["starts"][u + 1]
        if a == b:
            continue
        s_e, v_e = e["s"][a:b], e["v"][a:b]
        src = cs * n + s_e[None, :]
        cand = val[u][src] + w[a:b][None, :]
        if sched.kind == "period":
            c2 = (cs + 1) % M
            tz = c2 * n + (s_e[None, :] + step + sched.shift * (c2 == 0)) % n
        elif sched.kind == "word":
            g = boundary_of[v_e][None, :]
            skip = (g >= 1) & ((g - cs) % M == 0)
            tz = cs * n + (s_e[None, :] + step + sched.shift * skip) % n
        else:
            tz = (s_e[None, :] + step) % n
        cand, tz, src = cand.ravel(), tz.ravel(), src.ravel()
        tv = np.broadcast_to(v_e[None, :], (M, b - a)).ravel()
        edge = np.broadcast_to(np.arange(a, b)[None, :], (M, b - a)).ravel()
        flat = tv * Z + tz
        order = np.lexsort((cand, flat))
        last = np.r_[flat[order][1:] != flat[order][:-1], True]
        sel = order[last]
        cur = val[tv[sel], tz[sel]]
        sel = sel[cand[sel] > cur + 1e-12]
        val[tv[sel], tz[sel]] = cand[sel]
        ptr[tv[sel], tz[sel]] = edge[sel]
        prev[tv[sel], tz[sel]] = src[sel]
    end = lat.boundary[-1]
    z = int(np.argmax(val[end]))
    node, toks = end, []
    while True:
        p = ptr[node, z]
        if p == -1:
            break
        if p == -2:
            z = int(prev[node, z])
            toks.append((None, "_", lat.word[node] if node < lat.n else 0, lat.inner[node]))
            continue
        u = int(e["u"][p])
        m = (int(e["lo"][p]) | (int(e["hi"][p]) << 64)) & keymask
        kind = "!" if e["bang"][p] else ("read" if m else "?")
        v = int(e["v"][p])
        toks.append(((m & -m).bit_length() - 1 if m else None, kind, lat.word[u], lat.inner[u] and lat.inner[v]))
        z = int(prev[node, z])
        node = u
    toks.reverse()
    return toks


@dataclass(frozen=True)
class Schedule:
    kind: str  # none / period / latin / cipher / word
    every: int
    shift: int
    step: int

    @property
    def phases(self) -> int:
        return 1 if self.kind == "none" else self.every

    @property
    def name(self) -> str:
        if self.kind == "none":
            return "no skip"
        d = {1: "+1", -1: "-1"}.get(self.shift) or ("+step" if self.shift == self.step else "-step")
        return f"{self.kind} {self.every} {d}"


NONE = Schedule("none", 1, 0, 0)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
