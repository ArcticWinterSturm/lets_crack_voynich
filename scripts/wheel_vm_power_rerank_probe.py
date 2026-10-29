"""
Power probe for wheel_vm_power_rerank, before any rerank of the 160 jobs: which score of the decoded text tells a
reading from mush when the decoder itself carries a language? The first look (data/wheel_vm_power_rerank_run.txt)
scored the bigram Viterbi decode by a trigram of Latin and the ceiling (the true program at the drawn settings,
letters back 0.36 / 0.53 / 0.50) came out at z 0.1 / -0.1 / 0.3 against the same program decoding random-words
pages: the decode is Latin-like by construction on any page, so a score that rewards Latin-likeness sees nothing.

Question  Does a score the bigram decoder cannot manufacture see the ceiling, put the true program above its twin
          and stay quiet on a page of random words that the search itself set up?
Measure   four scores of the decoded stream (rerank.segments: the decoded letters, a slipped word breaks a run),
          each per letter under geo_readback.LatinModel (the search's language, the held-out text as the search):
            tri        bigram decode (the search's Machine), mean log2 P of the trigram (the first look, as reference);
            gain       bigram decode, mean over the trigram positions of log2 P3(c | a b) - log2 P2(c | b): what the
                       trigram knows beyond the bigram the decoder used; on a stream drawn from the bigram its
                       expectation is <= 0 (Gibbs), on Latin it is the letters' conditional information;
            flat tri   the same program decoded with a flat language (unigram and bigram uniform: only the program's
                       structural score chooses the letters), mean log2 P of the trigram;
            flat gain  the flat decode, the gain as above.
Null      the same program at the same settings, same decoder, on NULL_PAGES pages of random words of the same lengths
          (wheel_vm.random_words_page, seeds NULL_SEED + k); z per row.
Control   per score, registered before the run: (1) the ceiling rows of draws whose ceiling reads (letters back
          >= 0.3 and >= 2x chance) z >= 3; (2) the true program above its twin (z true - z twin > 0) in A and B of
          seed 0, both at the settings their search found (the twin = the best program by excess one axis away);
          (3) a page of random words (seed RANDOM_SEED) taken as the cipher, its settings searched by floor 1 for
          the true program and the twin, then decoded and scored against the nulls at those settings: z < 3 (the
          search's freedom does not make a reading). A score that passes all three goes to the rerank.
Letters   a probe of the `letters` column of the first look (560-830 letters a page against 2500 plain letters,
          letters back up to 0.50): per ceiling the letters of segments() against the decoded words' lengths and
          the plain letters of the taken words.
Bound     (--bound, its own registration, written after the first run of this probe failed every score): can any
          score of a decoded stream see a reading on one page of f66r at all? The streams are the true plain letters of
          the taken words (what a perfect reading gives) and the same with a share p of the letters replaced by a
          random class (BOUND_SHARES; the ceilings read 0.36-0.53), against the null of the probe (the true program
          at the drawn settings decoding NULL_PAGES random-words pages, bigram and flat decoder). Scores tri, gain
          and lex = the share of letters covered by Latin words of LEX_MIN letters or more (the words of the
          Latin model's training lines folded into the 17 classes, non-overlapping, the most letters covered; a
          dictionary match of whole words is what a bigram does not put into a stream). Check: p 0.5 z >= 3 for
          the score that would carry the ceilings.
          Prediction (written before the bound run) 27 Oct: the perfect reading z >= 3 for tri and gain against the
          bigram decoder's null (the null sd 0.2-0.3 bits a letter is wide, the true text is -3.2 against -3.5),
          p 0.5 under 3 for both (it is about the ceilings, which gave 0.1 and 0.7); lex above both at p 0.5 if any
          score carries, z 3-6. If p 0.5 is under 3 for every score, no score of one page's stream sees a 0.5
          reading: the measure needs more text than a page, not another score.
Merges    the plain text into the 17 classes of the row; nothing on the cipher side.
Prediction (written before the run) 27 Oct: letters: segments() loses nothing; the decoded words hold fewer letters
          than the plain text because a word decodes to the letters it took (the column is right, letters back is
          per taken word). tri: ceiling z ~0 as in the first look (fails). gain: ceiling z >= 3 in B and C (0.5
          read), A 2-4; true over twin in B, A open (the true program reads 0.21 at its found start, the twin 0.07);
          random words z < 3. flat tri and flat gain: the flat decode reads less (letters back of the ceiling 0.1-0.3,
          the bigram resolved the homophones); ceiling z >= 3 where it keeps >= 0.2; random words z < 3 unless the
          settings searched on the random page favour it. If no score passes all three, the rerank has no measure.

Run from data/ (local, one process):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_power_rerank_probe.py try/try_wheel-vm-power_20261026T22524*.txt try/try_wheel-vm-power_20261026T225250*.txt > wheel_vm_power_rerank_probe_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import argparse
import functools
import dataclasses
import numpy as np
import wheel_vm as vm
from box.plaintext import latin17
from box.wheel import readback
import wheel_vm_power as power
import wheel_vm_power_merge as merge
import wheel_vm_power_rerank as rerank
from box import report
from box import control
from box import sources

TOP = 5
NULL_PAGES = 12
NULL_SEED = 100
RANDOM_SEED = 500
MEASURES = ("tri", "gain", "flat tri", "flat gain", "lex")
TWIN_PHASES = ("A", "B")
RULE = control.Rule(
    holds="z >= 3",
    checks=tuple(
        check
        for m in MEASURES
        for check in (
            control.Check(f"{m}: sees the ceiling", f"ceiling reads | {m}", "z >= 3", "every"),
            control.Check(f"{m}: true over twin", f"true over twin | {m}", "value > 0", "every"),
            control.Check(f"{m}: quiet on random words", f"random words | {m}", "z < 3", "every"),
        )
    ),
    power=None,
    show=("value", "letters", "null mean", "null sd", "z"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\n\nRun from")[0],
    changes=(
        "27 Oct, after the first run (every score of the four failed: ceiling z <= 0.8, the true program under its twin)\n"
        "  and the bound run (--bound: the true plain text against this null; tri and gain z 1.7-3.0 even on the perfect\n"
        "  text, lex z 17-31, at p 0.25 z 4.3-8.4, at p 0.5 0.9-1.7 with letters replaced one by one): lex (the bigram\n"
        "  decode, the share of letters covered by Latin words of 5-14 letters) added as a fifth score. Prediction for it:\n"
        "  the decode errs by words, not letters, so it keeps longer right runs than the bound's p 0.5: ceiling z >= 3 in B\n"
        "  and C (0.53, 0.50), A 1-3 (0.36); the true program over the twin in A (0.21 against 0.07) and B (0.38 against\n"
        "  0.21); random words z < 3. Nothing else changed."
    ),
)
BOUND_SHARES = (0.0, 0.25, 0.5)
BOUND_SCORES = ("tri", "gain", "lex")
LEX_MIN = 5
LEX_MAX = 14
BOUND_RULE = control.Rule(
    holds="z >= 3",
    checks=tuple(
        control.Check(f"{world}decoder, {m}: sees a 0.5 reading", f"plain p 0.50 | {world}decoder | {m}", "z >= 3", "every")
        for world in ("", "flat ")
        for m in BOUND_SCORES
    ),
    power=None,
    show=("value", "letters", "null mean", "null sd", "z"),
    prediction=__doc__.split("Prediction (written before the bound run) ")[1].split("\nMerges")[0],
)


def main() -> None:
    args = parse_args()
    started = time.time()
    draws, skipped, _ = merge.load(args.inputs)
    base = readback.Page.of_f66r()
    if args.bound:
        bound(draws, base)
        print(f"{time.time() - started:.0f} s")
        return

    run = control.Control("wheel_vm_power_rerank_probe", RULE, measure, seed=0, script=__file__)
    print(run.header(sources.banner(*base.provenance)))
    for line in skipped:
        print(f"  left out: {line}")
    if not draws:
        raise ValueError("no complete draw")

    world = readback.World.build()
    worlds = {"": world, "flat ": dataclasses.replace(world, lm=flat(world.lm))}
    progress = report.Progress(report.job_name(), total=len(draws), part="draw", unit="draw")
    for (phase, seed), shards in sorted(draws.items()):
        at = time.time()
        draw, ranked = rerank.redraw(world, base, phase, seed, shards)
        for line in probe_draw(run, world.lm, worlds, draw, ranked, phase, seed):
            print(line, flush=True)
        print(f"  phase {phase} seed {seed}: {time.time() - at:.0f} s", file=sys.stderr, flush=True)
        progress.advance(1, f"phase {phase} seed {seed}")
    progress.finish()
    print(run.report())
    print(f"{time.time() - started:.0f} s")


def flat(lm: latin17.LatinModel) -> latin17.LatinModel:
    """The language without letters: unigram and bigram uniform over the 17 classes, word lengths kept."""
    p = -math.log2(vm.NPLACE)
    return dataclasses.replace(lm, unigram=np.full(vm.NPLACE, p), bigram=np.full((vm.NPLACE, vm.NPLACE), p), _powers={})


def stats(lm: latin17.LatinModel, parts: list[list[int]]) -> dict[str, float]:
    """Per letter: the trigram's log2 P, and the trigram's gain over the bigram at every position with two before."""
    letters = sum(len(part) for part in parts)
    tri = sum(lm.log2_trigram(part) for part in parts)
    gain, positions = 0.0, 0
    for part in parts:
        xs = np.asarray(part, dtype=np.int64)
        if len(xs) > 2:
            gain += float((lm.trigram[xs[:-2], xs[1:-1], xs[2:]] - lm.bigram[xs[1:-1], xs[2:]]).sum())
            positions += len(xs) - 2
    return {"tri": tri / letters if letters else math.nan, "gain": gain / positions if positions else math.nan, "letters": letters}


def measure(data, rng) -> dict[str, float]:
    """data = (LatinModel, parts, score name): the score of one decoded stream."""
    lm, parts, name = data
    got = stats(lm, parts)
    if name == "lex":
        got["lex"] = sum(covered(part, latin_lexicon()) for part in parts) / got["letters"] if got["letters"] else math.nan
    return {"value": got[name.split()[-1]], "letters": got["letters"]}


def difference(data, rng) -> dict[str, float]:
    """data = (z of the true program, z of the twin)."""
    return {"value": data[0] - data[1]}


class Pages:
    """Machines of one set of views for the cipher page, a random-words page and the null pages, per world."""

    def __init__(self, worlds: dict[str, readback.World], page: readback.Page) -> None:
        self.worlds = worlds
        self.pages: dict[str | int, readback.Page] = {"text": page, "random": vm.random_words_page(page, RANDOM_SEED)}
        self.pages |= {k: vm.random_words_page(page, NULL_SEED + k) for k in range(NULL_PAGES)}
        self.views: tuple[str, str] | None = None
        self.built: dict[tuple[str, str | int], vm.Machine] = {}
        self.reader: readback.Reader | None = None

    def machine(self, world: str, axes: dict, key: str | int) -> vm.Machine:
        if rerank.views_of(axes) != self.views:
            self.views, self.built = rerank.views_of(axes), {}
        if (world, key) not in self.built:
            m = vm.Machine(self.worlds[world], self.pages[key], self.worlds[world].real, "letter", vm.human_views(*self.views), reader=self.reader)
            self.reader = m.reader
            self.built[world, key] = m
        return self.built[world, key]

    def decoded(self, world: str, axes: dict, key: str | int, origin: int, beaks) -> list:
        return power.decode(self.machine(world, axes, key), axes, origin, beaks)

    def search(self, axes: dict, key: str | int) -> tuple[int, tuple[int, ...]]:
        """Floor 1's search on one page (vm.ReadBack.best): the best start and B per line under the search's language."""
        m = self.machine("", axes, key)
        image = m.assemble(vm.human_program(axes))
        best = None
        for start in vm.STARTS:
            lines = m.score(image, m.keys(page_in=list(start)), vm.LINE_SETTINGS, mode=2)
            total = float(lines.max(1).sum())
            if best is None or total > best[0]:
                best = (total, start[0], tuple(int(b) for b in lines.argmax(1)))
        return best[1], best[2]


def scored(run: control.Control, lm, pages: Pages, axes: dict, key: str, origin: int, beaks, kind: str, name: str, text: str) -> tuple[dict[str, float], dict[str, list]]:
    """Every score of one program at one setting on one page, each a row with its null; the z per score and the decodes."""
    z, reads = {}, {}
    for world in ("", "flat "):
        read = pages.decoded(world, axes, key, origin, beaks)
        reads[world] = read
        nulls = [rerank.segments(pages.decoded(world, axes, k, origin, beaks)) for k in range(NULL_PAGES)]
        for m in MEASURES:
            if not m.startswith(world) or (world == "" and m.startswith("flat")):
                continue
            data = (lm, rerank.segments(read), m)
            label = f"{name} | {m}"
            row = run.candidate(label, text, data) if kind == "candidate" else run.manuscript(label, data, verdict=False)
            run.null(row, ((lm, null, m) for null in nulls), "value")
            z[m] = float(row.values["z"])
    return z, reads


def probe_draw(run: control.Control, lm, worlds: dict[str, readback.World], draw: power.Draw, ranked: list[vm.Ranked], phase: str, seed: int) -> list[str]:
    order = vm.by_excess(ranked)
    near = [i for i in order if i != 0 and power.distance(draw.programs[i], draw.axes) == 1]
    twin = near[0]
    chosen = sorted(set(order[:TOP]) | {0, twin}, key=lambda i: (rerank.views_of(draw.programs[i]), i))
    pages = Pages(worlds, draw.page)
    moved = power.moved_plain(draw.taken)
    rank = {i: k + 1 for k, i in enumerate(order)}
    out = [
        "",
        f"phase {phase} seed {seed}: text {draw.text}; drawn start {draw.setting.origin}; twin = program {twin} ({power.differences(draw.axes, draw.programs[twin])})",
        f"  {'row':34} {'rank':>4} {'back':>6} {'flatbk':>6} {'start':>5}  " + " ".join(f"{'z ' + m:>11}" for m in MEASURES),
    ]

    def line(label: str, k, reads: dict, z: dict, start) -> str:
        back = latin17.letters_back(reads[""], draw.taken)
        flat_back = latin17.letters_back(reads["flat "], draw.taken)
        return f"  {label:34} {k:>4} {back:6.3f} {flat_back:6.3f} {start:5d}  " + " ".join(f"{z[m]:11.2f}" for m in MEASURES)

    z_of = {}
    for i in chosen:
        axes, r = draw.programs[i], ranked[i]
        who = "the true program" if i == 0 else power.differences(draw.axes, axes)
        z, reads = scored(run, lm, pages, axes, "text", r.start[0], r.beaks, "beside", f"phase {phase} seed {seed:02d} | program {i} ({who})", "")
        z_of[i] = z
        out.append(line(f"program {i}{' (twin)' if i == twin else ''}"[:34], rank[i], reads, z, r.start[0]))

    axes = draw.axes
    ceiling_read = pages.decoded("", axes, "text", draw.setting.origin, draw.setting.beaks)
    back, chance = latin17.letters_back(ceiling_read, draw.taken), latin17.letters_back(ceiling_read, moved)
    name = "ceiling reads" if power.reads(back, chance) else "ceiling under the share"
    z, reads = scored(run, lm, pages, axes, "text", draw.setting.origin, draw.setting.beaks, "candidate", name, f"{phase} {seed}")
    out.append(line(f"ceiling ({name})", "-", reads, z, draw.setting.origin))
    decoded_letters = sum(len(w) for w in ceiling_read if w is not None)
    out.append(
        f"  letters probe (ceiling): segments {sum(len(p) for p in rerank.segments(ceiling_read))}, decoded words {decoded_letters} in {sum(w is not None for w in ceiling_read)} of {len(ceiling_read)} words; plain letters of the taken words {sum(len(t) for t in draw.taken)}; letters back {back:.3f} x plain = {back * sum(len(t) for t in draw.taken):.0f}"
    )

    for m in MEASURES:
        title = "true over twin" if phase in TWIN_PHASES else "true over twin (not checked)"
        run.candidate(f"{title} | {m}", f"{phase} {seed}", (z_of[0][m], z_of[twin][m]), difference)

    for i in (0, twin):
        axes = draw.programs[i]
        origin, beaks = pages.search(axes, "random")
        z, reads = scored(run, lm, pages, axes, "random", origin, beaks, "candidate", "random words", f"{phase} {seed} program {i}")
        out.append(f"  random words page, program {i}, its own search: start {origin}; " + ", ".join(f"z {m} {z[m]:.2f}" for m in MEASURES))
    return out


def bound(draws: dict, base: readback.Page) -> None:
    """The bound run: the true plain letters, and with a share replaced, against the probe's null."""
    run = control.Control("wheel_vm_power_rerank_probe_bound", BOUND_RULE, measure, seed=0, script=__file__)
    print(run.header(sources.banner(*base.provenance)))
    world = readback.World.build()
    worlds = {"": world, "flat ": dataclasses.replace(world, lm=flat(world.lm))}
    print(f"lexicon: {len(latin_lexicon())} folded Latin words of {LEX_MIN}-{LEX_MAX} letters")
    progress = report.Progress(report.job_name(), total=len(draws), part="draw", unit="draw")
    for (phase, seed), shards in sorted(draws.items()):
        draw, _ = rerank.redraw(world, base, phase, seed, shards)
        pages = Pages(worlds, draw.page)
        plain = [c for word in draw.taken for c in word]
        said = []
        for name in worlds:
            nulls = [rerank.segments(pages.decoded(name, draw.axes, k, draw.setting.origin, draw.setting.beaks)) for k in range(NULL_PAGES)]
            for p in BOUND_SHARES:
                stream = [run.rng.randrange(vm.NPLACE) if run.rng.random() < p else c for c in plain]
                for m in BOUND_SCORES:
                    row = run.candidate(f"plain p {p:.2f} | {name}decoder | {m}", f"{phase} {seed}", (world.lm, [stream], m))
                    run.null(row, ((world.lm, null, m) for null in nulls), "value")
                    said.append(f"{name}{m} p {p:.2f} z {row.values['z']:.1f}")
        print(f"  phase {phase} seed {seed} ({len(plain)} plain letters): " + "; ".join(said), flush=True)
        progress.advance(1, f"phase {phase} seed {seed}")
    progress.finish()
    print(run.report())


@functools.cache
def latin_lexicon() -> frozenset[tuple[int, ...]]:
    """The folded words of the Latin model's training lines (geo_readback.LatinModel.trained: every Latin text but the held-out one, its first LM_LETTERS / texts letters)."""
    names = [text.name for text in sources.corpora.texts("latin") if text.name != latin17.PLANT_TEXT]
    per_text = latin17.LM_LETTERS // len(names)
    out = set()
    for name in names:
        taken = 0
        for line in sources.corpora.words("latin", tokenizer="model", only=name):
            for word in line:
                letters = latin17.fold(word)
                taken += len(letters)
                if LEX_MIN <= len(letters) <= LEX_MAX:
                    out.add(tuple(letters))
            if taken >= per_text:
                break
    return frozenset(out)


def covered(stream: list[int], lexicon: set[tuple[int, ...]]) -> int:
    """The most letters of a stream covered by non-overlapping lexicon words."""
    best = [0] * (len(stream) + 1)
    for i in range(1, len(stream) + 1):
        best[i] = best[i - 1]
        for k in range(LEX_MIN, min(LEX_MAX, i) + 1):
            if best[i - k] + k > best[i] and tuple(stream[i - k : i]) in lexicon:
                best[i] = best[i - k] + k
    return best[-1]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("inputs", nargs="+", help="checkpoints (.json) or try outputs (.txt) of wheel_vm_power")
    p.add_argument("--bound", action="store_true", help="the bound run: the true plain text against the probe's null")
    return p.parse_args()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, vm.VmError) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
