"""
The verdict on a finished family of the brute force (lamac_hruba.py) without its regrouped null (RemoteFox, 21 Oct
2026: "proč na to prostě nemůžeme najebat langdetect a detekovat jazyk?"), one job over named programs. The s3b
null had three faults (one draw, the cells' counts not kept under a dominant piece, the null's anneal stuck) and
the exact s3c null cannot measure ~99 % of the prevword programs, so neither test here uses a regrouping.

Question   --test read (A): does the program's reading of the manuscript look more like the language than its
           reading of the same text with the words shuffled across the lines? --test perm (B): does the program
           read the text better at the true places of the row than at permuted places?
Reading    as lamac_hruba (the canon: every reading of a word an alternative, k and t apart, p and f apart, the a
           family one unit, sh a bench with s, r or d, a bench with a tall glyph in all three orders); the arguments
           after this script's own are the family's lamac_hruba arguments (sample, reading, cap, rule of turns,
           tag, --plant ...), so the text, the cut and the turns are the job's.
read       per program the second stage of lamac_hruba_read: the key annealed at the turns of the rule (or of the
           page's coverage) in --chains chains of --moves moves, the best kept; on the text and on the text with
           its words shuffled across the lines (lamac_hruba.shuffled_words with the seed of nsh: the pages, the
           line lengths and the indicators stay, the order of the words goes and the rule's turns follow the new
           order). Measures of the output: lexicon = share of its letters inside lexicon words of 5 letters or
           more (Language.segment), bits per letter under the language's trigram model (Language.bits), and the
           anneal's bits per piece. The comparison is the shuffled text, no null of cells.
perm       per program the key annealed (--moves, one chain) at the rule's turns with the true places of the row
           and with --perms permutations of the 17 places (random.Random(100 + k), one per draw for the whole
           text, the indicator too). The program, the text, the cut, the anneal and its seed stay, only which
           unit stands on which place changes; the best offset is found per permutation as for the true places.
           The same words have a turn under every permutation, so bits per piece compare directly: gain_k =
           bits_k - bits_true. Also turn cover and letters per written piece (the drops at the unigram entropy
           taken out). Needs --turns indicator or prevword.
Control    --plant PROGRAM among the family's arguments (lamac_hruba: the language enciphered by that program in
           the manuscript's shape, the insert nulls and the scribe's errors as asked); --program the plant.
Output     one record per program in the checkpoint (records, finished), a line per program on stdout; a read
           record carries the key and the first lines of the first pages read (lamac_hruba_read's print).

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_verdict.py --test read --program "k2 opposite prev proj_above + prev prev proj_below" --job verdict_A_page_latin_00 --lang latin --sh bench --bench-order open --moves 1000000 --cap 1 --score s3 --null-text shuffled --sample 18 --tag shbench_open_s3b_cap1_nsh_s18
PYTHONPATH=../scripts python ../scripts/lamac_verdict.py --test perm --program "k2 prev proj_above + next opposite proj_below" --job verdict_B_prevword_k0_latin_00 --lang latin --sh bench --bench-order open --moves 20000 --cap 1 --turns prevword --step 0 --score s3 --null-text shuffled --sample 18 --tag shbench_open_s3b_cap1_prevword_k0_nsh_s18
"""

from __future__ import annotations

import io
import sys
import json
import time
import random
import argparse
import contextlib
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import lamac_hruba as hruba  # noqa: E402
import wheel_programs as wp  # noqa: E402
import lamac_hruba_read as hread  # noqa: E402
from language_model import Language  # noqa: E402

PERM_SEED = 100
NSH_SEED = 1009
SAMPLE_PRINT_LINES = 40
STATUS_DIR = Path("lamac_status")


def main() -> None:
    own, hruba_args = parse_args()
    run = load_run(hruba_args)
    records = load_records(own.checkpoint)
    done = {r["program"] for r in records}
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    if own.checkpoint:
        lamac.yield_to_holder(own.checkpoint, started_at)
    lamac.install_stop()
    print(f"{run.source}: {len(run.text)} lines on {len(set(run.pages))} pages; test {own.test}; {hruba_args.tag}; {hruba_args.moves} moves", flush=True)
    progress = Progress(own.checkpoint.stem if own.checkpoint else None, f"verdict-{own.test}", len(own.program))
    progress.total = sum(1 for name in own.program if name not in done) * anneals_per_program(own)
    for k, name in enumerate(own.program):
        if name in done:
            continue
        if lamac.stop_requested():
            print("   stopped on request between programs, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
        progress.step, progress.what = k + 1, name
        progress.put(force=True)
        started = time.time()
        line = read_program(own, run, name, progress) if own.test == "read" else permute_program(own, run, name, progress)
        line["seconds"] = round(time.time() - started)
        records.append(line)
        save(own.checkpoint, records, finished=False)
        print(describe(line), flush=True)
    save(own.checkpoint, records, finished=True)
    progress.finish()
    print("done")


def anneals_per_program(own: argparse.Namespace) -> int:
    """The work of one program counted in anneals: read anneals the text and the shuffled text in every chain, perm the true places and every permutation."""
    return 2 * own.chains if own.test == "read" else 1 + own.perms


def parse_args() -> tuple[argparse.Namespace, argparse.Namespace]:
    """This script's own options, then the rest parsed as lamac_hruba's (its checks of the tag and the rule included)."""
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    p.add_argument("--test", choices=("read", "perm"), required=True)
    p.add_argument("--program", action="append", required=True, help="a program as wheel_programs prints it; repeated")
    p.add_argument("--job", default=None, help="the job's name (the queue names the job by it)")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--chains", type=int, default=2, help="read: annealing chains per text, the best kept")
    p.add_argument("--perms", type=int, default=20, help="perm: permutations of the row's places")
    p.add_argument("--lines", type=int, default=3, help="read: lines printed of every page into the record")
    own, rest = p.parse_known_args()
    sys.argv = ["lamac_hruba.py", *rest]
    hruba_args = hruba.parse_args()
    if own.test == "perm" and hruba_args.turns == "coverage":
        p.error("--test perm needs --turns indicator or prevword: the coverage turns use no place of the row")
    return own, hruba_args


def load_run(args: argparse.Namespace) -> Run:
    """The job's text as lamac_hruba main builds it (the plant included), its turns relative to the offset, and the shuffled text of nsh."""
    reading = hruba.reading_of(args)
    tagged = lamac.page_lines(args.hand, args.sample, random.Random(11))
    pages = [words[0][1:] for words in tagged]
    lines = [words[1:] for words in tagged]
    wheel = wp.Wheel(kolo.load_rings())
    lang = Language(args.lang, "medieval")
    rule = hruba.turn_rule_of(args)
    plain: list[list[str]] = []
    source = f"hand {args.hand}"
    if args.plant:
        planted = sito.parse_program(args.plant)
        nulls = hruba.foreign_pieces_of(args, wheel, planted, lines)
        if args.plant_shape != "manuscript":
            raise ValueError("the plant of a verdict job is in the manuscript's shape (--plant-shape manuscript)")
        lines, _, plain = hruba.planted_lines_manuscript(wheel, planted, pages, lines, lang, random.Random(1011), args.cells, rule, args.plant_errors, nulls)
        source = f"the language {args.lang} enciphered by {args.plant}"
    text = [[hruba.word_readings(w, reading) for w in words] for words in lines]
    indicators: list[str | None] = [None] * len(text)
    if rule:
        text, indicators = hruba.split_indicators(text, rule)
    shuffled = hruba.shuffled_words(text, random.Random(NSH_SEED))
    return Run(args, wheel, lang, lamac.unigram_entropy(lang), reading, rule, pages, text, indicators, shuffled, plain, source)


def load_records(checkpoint: Path | None) -> list[dict]:
    """The records of an earlier attempt of the job (the store's copy when it got further)."""
    if checkpoint is None:
        return []
    lamac.pull_checkpoint(checkpoint)
    if not checkpoint.exists():
        return []
    return json.loads(checkpoint.read_text()).get("records", [])


def read_program(own: argparse.Namespace, run: Run, name: str, progress: Progress) -> dict:
    """Test A for one program: the second-stage reading of the text and of its shuffled words, the measures of both outputs."""
    device = program_device(run, name)
    line = {"program": name, "test": "read", "turn_matters": device.turn_matters}
    for label, text in (("text", run.text), ("shuffled", run.shuffled)):
        rel = None if run.rule is None else hruba.relative_turns(text, run.indicators, run.rule, hruba.row_places(run.wheel.rings))
        cut = [[device.cut(w) for w in words] for words in text]
        bits, turns, key, sc = best_chain(own.chains, run, device, cut, rel, label, progress)
        stream = sc.stream()
        _, lexicon = run.lang.segment(stream, min_len=5)
        written = hruba.written_pieces(device, cut, turns)
        line[label] = {"bits": round(bits, 4), "bits_per_letter": round(run.lang.bits(stream), 4), "lexicon": round(lexicon, 4), "letters_out": len(stream), "written": written, "pieces": sc.n}
        if label == "text":
            line["text"]["cover"] = round(sum(1 for row in cut for ps in row for p in ps if p in device.item_of) / max(1, sum(len(ps) for row in cut for ps in row)), 3)
            line["sample"] = printed_reading(device, run, cut, sc, turns, key, own.lines)
    line["lexicon_diff"] = round(line["text"]["lexicon"] - line["shuffled"]["lexicon"], 4)
    line["bits_per_letter_diff"] = round(line["shuffled"]["bits_per_letter"] - line["text"]["bits_per_letter"], 4)
    return line


def best_chain(chains: int, run: Run, device: hruba.ProgramDevice, cut: list[list[list[str]]], rel: list[list[int | None]] | None, label: str, progress: Progress) -> tuple[float, list[list[int | None]], dict, kolo.WheelScorer]:
    """The best of the chains, as lamac_hruba_read anneals them; the turn of every word with it."""
    found = []
    for k in range(chains):
        job = wheel_job(run, device)
        if rel is None:
            bits, line_turns, key, sc = hruba.anneal_at_coverage_turns(job, f"read:{label}{k}", device, cut, run.pages, run.args.state)
            found.append((bits, [[t] * len(row) for t, row in zip(line_turns, cut)], key, sc))
            progress.advance()
            continue
        bits, _, turns, key, sc = hruba.anneal_at_rule_turns(job, f"read:{label}{k}", device, cut, rel)
        found.append((bits, turns, key, sc))
        progress.advance()
    return min(found, key=lambda chain: chain[0])


def printed_reading(device: hruba.ProgramDevice, run: Run, cut: list[list[list[str]]], sc: kolo.WheelScorer, turns: list[list[int | None]], key: dict, n_lines: int) -> str:
    """lamac_hruba_read's key and first lines of the pages (manuscript, read, the plant's plain text), cut to SAMPLE_PRINT_LINES lines."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        hread.print_key(device, key, lamac.occurring(sc.by_out))
        hread.print_pages(run.pages, cut, sc, turns, run.indicators, run.plain, n_lines)
    return "\n".join(out.getvalue().strip("\n").splitlines()[:SAMPLE_PRINT_LINES])


def permute_program(own: argparse.Namespace, run: Run, name: str, progress: Progress) -> dict:
    """Test B for one program: the anneal at the true places of the row and at every permutation of them."""
    device = program_device(run, name)
    cut = [[device.cut(w) for w in words] for words in run.text]
    places = hruba.row_places(run.wheel.rings)
    true = at_places(run, device, cut, places)
    progress.advance()
    permuted = []
    for k in range(own.perms):
        order = list(range(kolo.ROW_PLACES))
        random.Random(PERM_SEED + k).shuffle(order)
        permuted.append(at_places(run, device, cut, {unit: order[place] for unit, place in places.items()}))
        progress.advance()
    gains = sorted(round(p["bits"] - true["bits"], 4) for p in permuted)
    return {"program": name, "test": "perm", "turn_matters": device.turn_matters, "true": true, "permuted": permuted, "gains": gains, "min_gain": gains[0], "above": sum(g > 0 for g in gains), "perms": len(gains)}


def at_places(run: Run, device: hruba.ProgramDevice, cut: list[list[list[str]]], places: dict[str, int]) -> dict:
    """One anneal at the rule's turns under the given places of the row (a fresh job: the same seed for every placing)."""
    rel = hruba.relative_turns(run.text, run.indicators, run.rule, places)
    offset, cover = hruba.best_offset(device, cut, rel)
    bits, _, turns, _, sc = hruba.anneal_at_rule_turns(wheel_job(run, device), "perm:states", device, cut, rel)
    written = hruba.written_pieces(device, cut, turns)
    letters = (bits * sc.n - (sc.n - written) * run.drop_cost) / max(1, written)
    return {"bits": round(bits, 4), "offset": offset, "turn_cover": round(cover, 4), "written": written, "letters": round(letters, 4)}


def program_device(run: Run, name: str) -> hruba.ProgramDevice:
    prog = sito.parse_program(name)
    return hruba.ProgramDevice(run.wheel, prog, hruba.table_key(run.wheel, prog), run.reading, run.args.foreign, run.args.cells)


def wheel_job(run: Run, device: hruba.ProgramDevice) -> kolo.WheelJob:
    """kolo.WheelJob with the job's settings and no checkpoint of its own; fresh per anneal, so no phase is taken from an earlier one by its name."""
    job_args = argparse.Namespace(**vars(run.args))
    job_args.checkpoint, job_args.status_dir = None, None
    job = kolo.WheelJob(job_args, run.lang, run.drop_cost, device, {0: 0})
    job.state = {"done": {}, "phase": None}
    return job


def save(checkpoint: Path | None, records: list[dict], finished: bool) -> None:
    """The records onto the disk and into the store."""
    if checkpoint is None:
        return
    data = json.dumps({"records": records, "finished": finished, "done": {}}, ensure_ascii=False).encode()
    checkpoint.parent.mkdir(parents=True, exist_ok=True)
    tmp = checkpoint.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(checkpoint)
    lamac.push_checkpoint_bytes(checkpoint.stem, data, force=True)


def describe(line: dict) -> str:
    if line["test"] == "read":
        t, s = line["text"], line["shuffled"]
        return f"   {line['program']:<60} cover {t['cover']:.2f} | text: lexicon {t['lexicon']:.3f} bits/letter {t['bits_per_letter']:.3f} bits {t['bits']:.3f} written {t['written']} | shuffled: lexicon {s['lexicon']:.3f} bits/letter {s['bits_per_letter']:.3f} bits {s['bits']:.3f} written {s['written']} | lexicon diff {line['lexicon_diff']:+.3f} | {line['seconds']} s"
    t = line["true"]
    return f"   {line['program']:<60} true: bits {t['bits']:.4f} turn cover {t['turn_cover']:.3f} letters {t['letters']:.3f} | permuted: gain min {line['min_gain']:+.4f} median {line['gains'][len(line['gains']) // 2]:+.4f} max {line['gains'][-1]:+.4f} | true better than {line['above']}/{line['perms']} | {line['seconds']} s"


@dataclass
class Progress:
    """
    The job's status head in the form lamac_view.PROGRESS reads, the work counted in anneals (solver_kolo.Progress's
    shape); lamac.put_status lets one through every STATUS_EVERY seconds, the start of a program and the end forced.
    No name (no checkpoint) = no status.
    """

    name: str | None
    stage: str
    steps: int
    step: int = 0
    what: str = ""
    total: int = 0
    done: int = 0
    started: float = field(default_factory=time.time)

    def advance(self) -> None:
        self.done += 1
        self.put()

    def finish(self) -> None:
        self.done = self.total
        self.step, self.what = self.steps, "done"
        self.put(force=True)

    def put(self, force: bool = False) -> None:
        if self.name is None:
            return

        elapsed = time.time() - self.started
        speed = self.done / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / speed / 60:.0f} min" if self.done else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        head = f"{self.name} @{lamac.machine_name()}  {self.stage} {self.step}/{self.steps} {self.what}  {pct:.0f}%  {speed:,.3f} conf/s  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        lamac.put_status(self.name, head + "\n", STATUS_DIR, force=force)


@dataclass
class Run:
    """The job's fixed inputs: its lamac_hruba arguments, the wheel, the language, the text with its turns' indicators and the shuffled text."""

    args: argparse.Namespace
    wheel: wp.Wheel
    lang: Language
    drop_cost: float
    reading: hruba.Reading | None
    rule: hruba.TurnRule | None
    pages: list[str]
    text: list[list[tuple[tuple[str, ...], ...]]]
    indicators: list[str | None]
    shuffled: list[list[tuple[tuple[str, ...], ...]]]
    plain: list[list[str]]
    source: str


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
