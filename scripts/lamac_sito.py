"""
The sieve of wheel procedures run forwards (RemoteFox, 14 Oct 2026 evening: "zkusit to opačně; generovat tím šifry
a podívat se na jejich statistické properties; pokud nedělají voynichštinu, tak víme, že to nebude ono"). For a
program on the wheel of f57v and a device variant (where the wheel is cut), real Old French is enciphered with the
program, and the text that comes out is held against the manuscript: first the cheap counts that a key cannot
change (how many kinds of endings, beginnings and frames the device produces against the manuscript's), then, for
the programs that survive, the 38 measures of metrics.py against the range of language B. A program that writes
three times as many frames as the book has, or misses most of the measures, is out before any annealing.

Device   the cut between rings 2 and 3 is sure (RemoteFox); the second cut, if any, is between 1 and 2 or
         between 3 and 4 (--cuts 23, 23+12, 23+34): every cut is one more turn. The centre goes with ring 4.
Text     the held-out text of the language, as many words as the manuscript sample (--words), shaped into the
         paragraphs and lines of language B (metrics.in_lines_of_b); the turns are set per paragraph (page) and
         advance one click per line (pageline, as the breakers run).
Key      letter -> item of the start ring: random keys (--keys) and one by frequency (the commonest letters on the
         items that write the commonest pieces); the best key counts. A letter whose piece is None is dropped.
Counts   kinds of endings, beginnings and frames (word_parts) in the enciphered text against the manuscript's on
         the same number of words; a program that makes MORE kinds than --ratio times the manuscript's is out
         (RemoteFox: a turn that multiplies the endings is not it); fewer kinds never put a program out, since
         the key uses only as many items as the alphabet has letters.
Alphabet both sides in the alphabet of the wheel before any count or measure (canon_alphabet.to_wheel, one
         function): ch -> e e, a bench gallows -> gallows e e (--bench tee, the default; ete, eet), t -> k, f -> p,
         runs of i -> i; sh a glyph (--sh glyph, the default, the reading of the runs before 19 Oct) or the bench
         with s, r or d in the order of --bench (--sh s|r|d: sh -> s e e with tee); the manuscript is read
         without the corpus's own merging (which makes sh -> ch) and converted, the cipher and its null are
         converted as the wheel writes them, both sides in the same reading. Before v3 the
         manuscript was in the alphabet of the transcription and the cipher in the wheel's, so a book word with
         ch never met a cipher word with e e (records v2 and older).
Measures metrics.measured on the stack "careful", converted, against ranges made again in the alphabet of the
         wheel from B, B1, B2 as metrics.tables makes the stored ones: how many of the measures fall inside, and
         the share of the enciphered words that are words of the book ("words found in B", converted).
Null     the same program on the wheel with the text of every ring shuffled among its arcs (as lamac_hruba); the
         verdict of a program is its distance from its null (gain = inside - null_inside, and the known share
         against the null's), never the bare count: the calibration program scores 4 of 36 and so does its null,
         so the measures alone see the lengths of the pieces, not the text of the wheel. A sieve where every
         program ties with its null has not seen the wheel; it says nothing about the book.
Calibration (--calibrate): the manuscript's own pages must pass both verdicts, Old French under a plain random
         substitution of letters by glyphs must fail the measures, and Old French enciphered with the program of
         the I120 calibration (k2 below proj_below) must not be put out by the counts; its measures are the
         baseline of what a wheel program scores.

Plant    `--plant "k2 below proj_below" --programs sample.jsonl`: the integration test. The book is replaced by a
         text we encipher ourselves with that program, and the sieve over the sample (plus the program) must put
         it first; the last line says FOUND / close / MISSED with its rank.

Programs `--programs <path or name>`, resolved in this order: the path as given when it exists here; a file of
         that name beside VOYNICH_PROGRAMS; data/<name>; else, with a store, voynich/programs/<name>.gz from the kv
         store, gunzipped, checked against the sha256 of voynich/programs/<stem>.meta when there is one, and kept
         as data/<name> for the next shard. Without --programs: VOYNICH_PROGRAMS, else
         data/wheel_programs_list.jsonl. A job line names the list by its file name, never by one machine's path.
Lists    `--tag v2` marks a run over another list (the second: emits first2/first3/last2/last3 and the `or`
         join, 631 256 programs): the job is sito_<k>of<n>_<lang>_c<cuts>_<tag> and every record carries
         "list": "<tag>" ("v1" without a tag), so the overview and a rank keep the lists apart.
Homophones `--homophones H --choose cycle|prev|pos --tag h2cycle` (RemoteFox, 16 Oct 2026: "ty homofonní síta tam
         narvi"): a letter maps to up to H items of the start ring instead of one. The slots are the ring's own
         repeated texts (ring 4: l 5x, r s y 3x, o d x 2x): among the items that write a piece under the program,
         the items of one text form a group in ring order, cut into slots of at most H items (l with H=2: two
         pairs and a single). While there are fewer slots than plaintext letters, the first widest slot gives
         its last item away as a single slot, so every letter gets one before any gets two. The key by use
         gives the slots ordered by width, then by how many turns they write over all items, then by ring
         position, to the letters by frequency (the commonest letters on the widest slots); a random key
         shuffles the wide slots among themselves and the single ones among themselves, so a rare letter never
         takes a wide slot while a commoner one has a single. Which item of its slot a letter takes at an
         occurrence (--choose): cycle = round robin per letter over the whole text (no state from the text);
         prev = the alphabet index of the previous plaintext letter in the word (ord - ord("a")), slot 0 at the
         start of a word; pos = first letter 0, middle 1, last 2, mod the slot's width. prev and pos are the
         smallest cipher with state. The null and the plant go through the same slots and the same choice;
         records carry "homophones" and "choose". A homophone run needs --tag, so its job and checkpoint
         (sito_..._<tag>) never meet the plain run of the same programs. --homophones 1 is today's sieve.
Readings `--sh s --bench ete --tag shs_ete`: one reading of sh for the whole book and the cipher (the sieve is a
         forward measure, it does not pick a reading per word). A reading of sh needs a --tag that names it
         (sh<sign> and the bench order as parts of the tag, e.g. shs_ete), so every reading has its own job and
         checkpoint (sito_..._shs_ete_m3) and never meets a run with sh as a glyph; records carry "sh".

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_sito.py --calibrate
PYTHONPATH=../scripts python ../scripts/lamac_sito.py --programs $VOYNICH_PROGRAMS --shard 0 --shards 12 --lang ofr --cuts 23+12 --checkpoint checkpoints/sito_0of12_ofr_c23-12_m3.json
PYTHONPATH=../scripts python ../scripts/lamac_sito.py --programs wheel_programs_list_v2.jsonl --tag v2 --shard 0 --shards 600 --lang ofr --cuts 23 --checkpoint checkpoints/sito_0of600_ofr_c23_v2_m3.json
PYTHONPATH=../scripts python ../scripts/lamac_sito.py --programs wheel_programs_list.jsonl --homophones 2 --choose cycle --tag h2cycle --shard 0 --shards 600 --lang ofr --cuts 23 --checkpoint checkpoints/sito_0of600_ofr_c23_h2cycle_m3.json
A checkpoint (and the job, lamac_queue.job_name) ends in _m<RECORD_VERSION>: the version of the measures.
"""

from __future__ import annotations

import io
import os
import sys
import gzip
import json
import time
import random
import hashlib
import argparse
import functools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import metrics  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import wheel_programs as wp  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from word_parts import parts  # noqa: E402
from language_model import Language  # noqa: E402

STACK = "careful"
RECORD_VERSION = 3
MEASURE_MARK = f"_m{RECORD_VERSION}"
PLANT = ""
CHOOSE = ("cycle", "prev", "pos")
CUTS = {"23": ((2, 3),), "23+12": ((2, 3), (1, 2)), "23+34": ((2, 3), (3, 4))}
DATA = Path(__file__).resolve().parent.parent / "data"
DEFAULT_PROGRAMS = "wheel_programs_list.jsonl"
RANGE_PIECES = ("B", "B1", "B2")
STORE_PROGRAMS = "voynich/programs"


def main() -> None:
    args = parse_args()
    rng = random.Random(args.seed)
    wheel = wp.Wheel(kolo.load_rings())
    ref = manuscript_reference(args.words, args.bench, sh_reading(args))
    book, bounds, known = ref.counts, ref.bounds, ref.known
    print(f"manuscript in the alphabet of the wheel (bench gallows {args.bench}, sh {args.sh}, {book['words']} words): endings {book['endings']}, beginnings {book['beginnings']}, frames {book['frames']}; measures ranged {len(bounds)}", flush=True)
    if args.calibrate:
        calibrate(ref, args, rng)
        return

    lang = Language(args.lang, "medieval")
    plain = plain_words(lang, args.words, rng)
    cuts = CUTS[args.cuts]
    if args.plant:
        global PLANT
        PLANT = args.plant
        planted = parse_program(args.plant)
        book, bounds, known = planted_reference(wheel, planted, cuts, lang, args)
        print(f"planted {planted} as the book: endings {book['endings']}, beginnings {book['beginnings']}, frames {book['frames']}; measures ranged {len(bounds)}", flush=True)
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
        lamac.yield_to_holder(args.checkpoint, started_at)
    records = current_records(json.loads(args.checkpoint.read_text()).get("records", [])) if args.checkpoint and args.checkpoint.exists() else []
    done = {r["program"] for r in records}
    programs = read_programs(programs_file(args.programs), args.shard, args.shards) if args.programs != "smoke" else [wp.Program(2, ("below",), "proj_below")]
    if args.plant and args.plant not in {str(p) for p in programs}:
        programs.append(parse_program(args.plant))
    print(f"programů v střípku {len(programs)}, řezy {args.cuts}, jazyk {args.lang}, slov {len(plain)}", flush=True)
    lamac.install_stop()
    run_started, run_done = time.time(), 0
    for k, prog in enumerate(programs):
        if lamac.stop_requested():
            print("   zastaveno na požádání mezi programy, checkpoint uložen", flush=True)
            sys.exit(lamac.STOPPED)
        name = str(prog)
        if name in done:
            continue
        if args.checkpoint:
            write_status(args, k, len(programs), name, run_started, run_done, records)
        t = time.time()
        line = sieve(wheel, prog, cuts, plain, book, bounds, known, args, rng)
        line["program"] = name
        line["list"] = args.tag or "v1"
        line["homophones"] = args.homophones
        line["choose"] = args.choose if args.homophones > 1 else None
        line["bench"] = args.bench
        line["sh"] = args.sh
        line["seconds"] = round(time.time() - t, 1)
        records.append(line)
        run_done += 1
        print(f"   {name:<60} koncovky ×{line['endings_ratio']:.2f} rámy ×{line['frames_ratio']:.2f} | " + describe(line) + f" | {line['seconds']} s", flush=True)
        if args.checkpoint:
            save(args.checkpoint, records, False, started_at)
    if args.plant:
        print(plant_verdict(records, args.plant), flush=True)
        if args.checkpoint:
            write_status(args, len(programs), len(programs), "hotovo", run_started, run_done, records)
    if args.checkpoint:
        save(args.checkpoint, records, True, started_at)


def parse_program(code: str) -> wp.Program:
    """The inverse of str(Program): `k2 below proj_below + facing prev whole`."""
    join = "or" if " | " in code else "cat"
    branches = code.split(" + " if " + " in code else " | ")
    head = branches[0].split()
    start, path1, emit1 = int(head[0][1:]), tuple(t for t in head[1:-1] if t != "·"), head[-1]
    if len(branches) == 1:
        return wp.Program(start, path1, emit1)
    tail = branches[1].split()
    return wp.Program(start, path1, emit1, tuple(t for t in tail[:-1] if t != "·"), tail[-1], join)


def planted_reference(wheel: wp.Wheel, prog: wp.Program, cuts: tuple, lang: Language, args) -> tuple[dict, dict, frozenset]:
    """The integration test of the sieve (RemoteFox 15 Oct: "poslat tam něco, co zašifrujeme sami, a zkusit to
    najít"): the book is not the manuscript but another sample of the language enciphered by `prog` with its
    key by use; its counts, its ranges (over three interleaved thirds, as the manuscript's ranges come from its
    pieces) and its words serve as the reference, and the sieve over any programs must put `prog` on top."""
    rng = random.Random(args.seed + 1000)
    plain = plain_words(lang, args.words, rng)
    pieces = reading_pieces(wheel, prog, args)
    key = keys_for(wheel, prog, plain, 0, rng, args.homophones, pieces)[0]
    text = encipher(wheel, prog, cuts, plain, key, rng, args.choose, pieces)
    known = frozenset(w for paragraph in text for line in paragraph for w in line)
    thirds = [[p for i, p in enumerate(text) if i % 3 == k] for k in range(3)]
    values = [measure(third, known) for third in thirds]
    if any(v is None for v in values):
        raise ValueError(f"the planted program {prog} gives a text too poor to measure; plant another")
    bounds = {name: metrics.range_of([v[name] for v in values]) for name in values[0] if metrics.ranged(STACK, name)}
    return count_kinds(text), bounds, known


def ranking_key(r: dict) -> tuple[float, int]:
    """Programs are ranked by the share of book words over their null first (the one measure that sees the text
    of the wheel) and by the gain of measures second (the measures mostly see the lengths of the pieces: the
    planted cipher's own null kept 23 of 36 on 15 Oct)."""
    return (r["known_share"] - r["null_known_share"], r["gain"])


def plant_verdict(records: list[dict], plant: str) -> str:
    """Where the planted program ended among the judged ones, by ranking_key."""
    mine = next((r for r in records if r["program"] == plant), None)
    if mine is None:
        return f"PLANT {plant}: not sieved"
    if "inside" not in mine or mine.get("gain") is None:
        return f"PLANT {plant}: FAILED, " + describe(mine)
    judged = sorted((r for r in records if r.get("gain") is not None), key=ranking_key, reverse=True)
    rank = 1 + judged.index(mine)
    word = "FOUND" if rank == 1 else ("close" if rank <= 3 else "MISSED")
    return f"PLANT {plant}: {word}, rank {rank} of {len(judged)} judged ({len(records)} sieved); " + describe(mine)


def describe(line: dict) -> str:
    """One record in words for the run output."""
    if "inside" not in line:
        return "measuring failed (text too poor)" if line.get("measured_failed") else {"kinds": "out: more kinds than the book", "cover": "out: writes under 30 % of the text", "degenerate": "out: too few kinds (no content)"}.get(line.get("out"), "out")
    if line.get("null_failed"):
        return f"measures in range {line['inside']}/{line['measures']}, book words {line['known_share']:.1%} | NULL FAILED ({line['null_failed']}: cover {line['null_cover']:.2f}, endings x{line['null_endings_ratio']:.2f}, frames x{line['null_frames_ratio']:.2f}), no verdict"
    return f"measures in range {line['inside']}/{line['measures']} (null {line['null_inside']}, gain {line['gain']:+d}) | book words {line['known_share']:.1%} (null {line['null_known_share']:.1%})"


def current_records(records: list[dict]) -> list[dict]:
    """Records of the current RECORD_VERSION only: older ones (before the null went through the same gates and
    the degenerate programs were kept out, 15 Oct 2026) are dropped and their programs sieved again."""
    return [r for r in records if r.get("v") == RECORD_VERSION]


def programs_file(given: str | None) -> Path:
    """
    The list of programs on this machine (a job line must not carry one machine's path): the path given when it
    exists here, else a file of that name beside VOYNICH_PROGRAMS, else data/<name>, else downloaded from the
    store into data/<name>. Without a name: VOYNICH_PROGRAMS itself, else data/wheel_programs_list.jsonl.
    """
    name = Path(given).name if given else DEFAULT_PROGRAMS
    candidates = [Path(given)] if given else []
    if os.environ.get("VOYNICH_PROGRAMS"):
        beside = Path(os.environ["VOYNICH_PROGRAMS"])
        candidates.append(beside.with_name(name) if given else beside)
    candidates.append(DATA / name)
    for path in candidates:
        if path.exists():
            return path

    api = lamac.remote_store()
    if api is None:
        raise FileNotFoundError(f"no list of programs here and no store: tried {', '.join(str(c) for c in candidates)}")
    return download_programs(api, name)


def download_programs(api, name: str) -> Path:
    """
    voynich/programs/<name>.gz from the kv store, gunzipped into data/<name> through a temporary file, checked
    against the sha256 in voynich/programs/<stem>.meta when the store has one.

    Raises:
        FileNotFoundError: When the store has no such list.
        ValueError: When the gunzipped list does not match the sha256 of its meta.
    """
    packed = api.kv_get_bytes(f"{STORE_PROGRAMS}/{name}.gz")
    if packed is None:
        raise FileNotFoundError(f"no list of programs {name} here nor in the store ({STORE_PROGRAMS}/{name}.gz)")

    meta = api.kv_get(f"{STORE_PROGRAMS}/{Path(name).stem}.meta")
    target = DATA / name
    tmp = target.with_name(f"{name}.{os.getpid()}.tmp")
    digest = hashlib.sha256()
    with gzip.open(io.BytesIO(packed)) as source, tmp.open("wb") as out:
        while chunk := source.read(1 << 20):
            digest.update(chunk)
            out.write(chunk)
    if meta and meta.get("sha256") and digest.hexdigest() != meta["sha256"]:
        tmp.unlink()
        raise ValueError(f"{name} from the store: sha256 {digest.hexdigest()} is not the meta's {meta['sha256']}")

    tmp.replace(target)
    print(f"   seznam programů {name} stažen ze store do {target} ({target.stat().st_size:,} B)".replace(",", " "), flush=True)
    return target


def read_programs(path: Path, shard: int, shards: int) -> list[wp.Program]:
    """Every shards-th program of the list (wheel_programs_list.jsonl: the tables file without the tables, or the
    tables file itself) from the shard-th."""
    out = []
    with path.open() as f:
        for k, line in enumerate(f):
            if k % shards != shard:
                continue
            d = json.loads(line)
            out.append(wp.Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d.get("path2") is not None else None, d.get("emit2"), d.get("join", "cat")))
    return out


def sieve(wheel: wp.Wheel, prog: wp.Program, cuts: tuple, plain: list[str], book: dict, bounds: dict, known, args, rng: random.Random) -> dict:
    """The program on the real wheel: the counts for every key, the best key's measures when the counts allow."""
    best = None
    pieces = reading_pieces(wheel, prog, args)
    for key in keys_for(wheel, prog, plain, args.keys, rng, args.homophones, pieces):
        text = encipher(wheel, prog, cuts, plain, key, rng, args.choose, pieces)
        counts = count_kinds(text)
        line = {"cuts": args.cuts, "words": counts["words"], "endings": counts["endings"], "beginnings": counts["beginnings"], "frames": counts["frames"],
                "endings_ratio": counts["endings"] / max(1, book["endings"]), "frames_ratio": counts["frames"] / max(1, book["frames"]), "cover": counts["words"] / max(1, len(plain))}
        if best is None or abs(line["frames_ratio"] - 1) < abs(best[0]["frames_ratio"] - 1):
            best = (line, text, key)
    line, text, key = best
    line["v"] = RECORD_VERSION
    verdict = gate(line, args.ratio, args.min_ratio)
    if verdict:
        line["out"] = verdict
        return line
    values = measure(text, known)
    if values is None:
        line["measured_failed"] = True
        return line
    line["inside"] = len(metrics.inside(values, bounds))
    line["measures"] = len(bounds)
    line["known_share"] = round(float(values.get("words found in B", 0.0)), 4)
    null_wheel = shuffled_wheel(wheel, rng)
    shuffled = encipher(null_wheel, prog, cuts, plain, key, rng, args.choose, reading_pieces(null_wheel, prog, args))
    null_counts = count_kinds(shuffled)
    null_line = {"cover": null_counts["words"] / max(1, len(plain)), "endings_ratio": null_counts["endings"] / max(1, book["endings"]), "frames_ratio": null_counts["frames"] / max(1, book["frames"])}
    line["null_cover"], line["null_endings_ratio"], line["null_frames_ratio"] = round(null_line["cover"], 3), round(null_line["endings_ratio"], 3), round(null_line["frames_ratio"], 3)
    null_out = gate(null_line, args.ratio, args.min_ratio)
    null_values = measure(shuffled, known) if not null_out else None
    if null_values is None:
        line["null_failed"] = null_out or "measure"
        line["null_inside"], line["null_known_share"], line["gain"] = None, None, None
        return line
    line["null_inside"] = len(metrics.inside(null_values, bounds))
    line["null_known_share"] = round(float(null_values.get("words found in B", 0.0)), 4)
    line["gain"] = line["inside"] - line["null_inside"]
    return line


def gate(line: dict, ratio: float, min_ratio: float) -> str:
    """Why a text does not get measured, or "": more kinds of endings or frames than `ratio` times the book's
    ("kinds"), less than 30 % of the plain text written ("cover"), or fewer kinds than `min_ratio` times the
    book's ("degenerate": one glyph over and over is not a key's doing, it is a program without content). The
    real text and its null go through the same gate."""
    if max(line["endings_ratio"], line["frames_ratio"]) > ratio:
        return "kinds"
    if line["cover"] < 0.3:
        return "cover"
    if min(line["endings_ratio"], line["frames_ratio"]) < min_ratio:
        return "degenerate"
    return ""


def measure(text: metrics.Text, known) -> dict | None:
    """The measures, or None when the text is too degenerate for them (a measure without a data point)."""
    import statistics
    try:
        return metrics.measured(text, known)
    except (statistics.StatisticsError, ZeroDivisionError, ValueError):
        return None


def encipher(wheel: wp.Wheel, prog: wp.Program, cuts: tuple, plain: list[str], key: dict[str, tuple[int, ...]], rng: random.Random, choose: str = "cycle", pieces: Pieces | None = None) -> metrics.Text:
    """Every word of the plain text as the pieces of its letters; the turns per paragraph, one click more per
    line; letters without a piece are dropped, words that come out empty are dropped. A letter with several
    items in its slot takes the one `choose` picks (see choose_item). `pieces` is the memo of `prog` on
    `wheel` to share between keys; a new one when not given."""
    pieces = pieces or Pieces(wheel, prog)
    shape = metrics.shape_of_b()
    at = 0
    text: metrics.Text = []
    seen: Counter[str] = Counter()
    for paragraph in shape:
        offsets = {cut: rng.randrange(kolo.TURNS) for cut in cuts}
        lines_out = []
        for k, size in enumerate(paragraph):
            if at >= len(plain):
                break
            turn = {cut: (offsets[cut] + k) % kolo.TURNS for cut in cuts}
            words = []
            for word in plain[at : at + size]:
                glyphs: list[str] = []
                for k, letter in enumerate(word):
                    if letter not in key:
                        continue
                    piece = pieces.glyphs(choose_item(key[letter], choose, word, k, seen), turn)
                    if piece:
                        glyphs.extend(piece)
                if glyphs:
                    words.append(tuple(glyphs))
            at += size
            if words:
                lines_out.append(words)
        if lines_out:
            text.append(lines_out)
        if at >= len(plain):
            break
    return text


class Pieces:
    """
    What one program writes on one wheel, cut into glyphs in the alphabet of the wheel (canon_alphabet; the
    manuscript side goes through the same conversion), memoised per (start item, turn): Wheel.run is a pure
    function of the three, and one text asks for the same few hundred pairs some 12 000 times. `convert=False`
    keeps the glyphs of the transcription (reverzni_solver matches pieces in that alphabet); `order` and `sh` are
    the reading (canon_alphabet.to_wheel), the same as the manuscript's.
    """

    def __init__(self, wheel: wp.Wheel, prog: wp.Program, convert: bool = True, order: str = canon.DEFAULT_ORDER, sh: str | None = None):
        self.wheel = wheel
        self.prog = prog
        self.cut = functools.partial(canon.wheel_glyphs, order=order, sh=sh) if convert else lambda piece: tuple(canon.GLYPHS.findall(piece))
        self.memo: dict[tuple, tuple[str, ...] | None] = {}

    def glyphs(self, item: int, turn) -> tuple[str, ...] | None:
        """The glyphs of Wheel.run(prog, item, turn), None where it writes nothing (an empty piece included)."""
        # An int turn is the clicks at the cut 2/3 (wheel_programs.cut_turn), the same as {(2, 3): turn}.
        key = (item, ((2, 3), turn)) if isinstance(turn, int) else (item, *turn.items())
        if key not in self.memo:
            piece = self.wheel.run(self.prog, item, turn)
            self.memo[key] = self.cut(piece) if piece else None
        return self.memo[key]


def choose_item(slot: tuple[int, ...], choose: str, word: str, k: int, seen: Counter[str]) -> int:
    """
    The item of a letter's slot at the k-th letter of `word`: cycle = the letter's occurrences so far in the
    text (counted in `seen`), prev = the alphabet index of the previous letter of the word (0 at its start),
    pos = 0 first, 1 middle, 2 last; all mod the slot's width.
    """
    if len(slot) == 1:
        return slot[0]

    letter = word[k]
    if choose == "cycle":
        index = seen[letter]
        seen[letter] += 1
    elif choose == "prev":
        index = ord(word[k - 1]) - ord("a") if k else 0
    else:
        index = 0 if k == 0 else (2 if k == len(word) - 1 else 1)
    return slot[index % len(slot)]


def keys_for(wheel: wp.Wheel, prog: wp.Program, plain: list[str], n_random: int, rng: random.Random, homophones: int = 1, pieces: Pieces | None = None) -> list[dict[str, tuple[int, ...]]]:
    """Random keys plus one by frequency: the commonest letters on the slots that write pieces most often (one
    item each, or up to `homophones` items of one repeated text of the ring, see homophone_slots)."""
    pieces = pieces or Pieces(wheel, prog)
    letters = [l for l, _ in Counter(c for w in plain for c in w).most_common()]
    use = {i: sum(1 for t in range(kolo.TURNS) if pieces.glyphs(i, t) is not None) for i in range(len(wheel.rings[prog.start]))}
    writing = [i for i in use if use[i]]
    if homophones == 1:
        keys = []
        for _ in range(n_random):
            shuffled = list(writing)
            rng.shuffle(shuffled)
            keys.append({l: (i,) for l, i in zip(letters, shuffled)})
        by_use = sorted(writing, key=lambda i: -use[i])
        keys.append({l: (i,) for l, i in zip(letters, by_use)})
        return keys

    slots = homophone_slots(wheel, prog.start, writing, use, len(letters), homophones)
    keys = []
    for _ in range(n_random):
        wide = [s for s in slots if len(s) > 1]
        single = [s for s in slots if len(s) == 1]
        rng.shuffle(wide)
        rng.shuffle(single)
        keys.append(dict(zip(letters, wide + single)))
    keys.append(dict(zip(letters, slots)))
    return keys


def homophone_slots(wheel: wp.Wheel, ring: int, writing: list[int], use: dict[int, int], n_letters: int, homophones: int) -> list[tuple[int, ...]]:
    """
    The writing items of `ring` grouped by their text in ring order, each group cut into slots of at most
    `homophones` items; while there are fewer slots than letters, the first widest slot gives its last item
    away as a slot of its own. Ordered by width, then by the turns its items write, then by ring position.
    """
    groups: dict[str, list[int]] = {}
    for i in writing:
        groups.setdefault(wheel.rings[ring][i][0], []).append(i)
    slots = [tuple(items[k : k + homophones]) for items in groups.values() for k in range(0, len(items), homophones)]

    while len(slots) < n_letters and any(len(s) > 1 for s in slots):
        widest = max(range(len(slots)), key=lambda k: len(slots[k]))
        slots.append(slots[widest][-1:])
        slots[widest] = slots[widest][:-1]
    return sorted(slots, key=lambda s: (-len(s), -sum(use[i] for i in s), s[0]))


def count_kinds(text: metrics.Text) -> dict[str, int]:
    words = [w for paragraph in text for line in paragraph for w in line]
    begins, ends, frames = set(), set(), set()
    for w in words:
        b, _, e = parts(w)
        if b:
            begins.add(b)
        if e:
            ends.add(e)
        frames.add((b, e))
    return {"words": len(words), "endings": len(ends), "beginnings": len(begins), "frames": len(frames)}


@dataclass(frozen=True)
class Reference:
    """What a cipher is held against: kinds of parts on the first words, the ranges of the measures, the known words."""

    counts: dict[str, int]
    bounds: dict[str, tuple[float, float]]
    known: frozenset
    text: metrics.Text


def sh_reading(args) -> str | None:
    """The sign written into the bench of sh, None for sh as a glyph."""
    return None if args.sh == "glyph" else args.sh


def reading_pieces(wheel: wp.Wheel, prog: wp.Program, args) -> Pieces:
    """The pieces of `prog` on `wheel` in the reading of the run (--bench, --sh), the manuscript's."""
    return Pieces(wheel, prog, order=args.bench, sh=sh_reading(args))


@functools.cache
def manuscript_reference(n_words: int, bench: str = canon.DEFAULT_ORDER, sh: str | None = None) -> Reference:
    """
    Language B, stack careful, read without the corpus's merging of free variants and converted by
    canon_alphabet.to_wheel (bench gallows in the order `bench`, sh as a glyph or the bench with `sh`), as the cipher is: the counts of kinds on the
    first n words, the ranges made again in this alphabet from B, B1 and B2 as metrics.tables makes the stored
    ones, and the words of B in this alphabet.
    """
    texts = {piece: canon.text_to_wheel(metrics.sample_text(STACK, piece, merged=False), bench, sh) for piece in RANGE_PIECES}
    return reference_of(texts["B"], [texts[piece] for piece in RANGE_PIECES], n_words)


def reference_of(text: metrics.Text, pieces: list[metrics.Text], n_words: int) -> Reference:
    """A reference from a text already in the alphabet of the wheel: counts on its first n words, ranges over `pieces` (the whole first), its words."""
    known = frozenset(w for paragraph in text for line in paragraph for w in line)
    values = [metrics.measured(piece, known) for piece in pieces]
    bounds = {name: metrics.range_of([v[name] for v in values]) for name in values[0] if metrics.ranged(STACK, name)}
    return Reference(count_kinds(first_words(text, n_words)), bounds, known, text)


def first_words(text: metrics.Text, n_words: int) -> metrics.Text:
    """The paragraphs of `text` up to the line that reaches n words."""
    kept, taken = [], 0
    for paragraph in text:
        kept.append([])
        for line in paragraph:
            if taken >= n_words:
                break
            kept[-1].append(line)
            taken += len(line)
    return [p for p in kept if p]


def plain_words(lang: Language, n_words: int, rng: random.Random) -> list[str]:
    words = list(lang.held_out)
    if len(words) <= n_words:
        return words
    start = rng.randrange(len(words) - n_words)
    return words[start : start + n_words]


def shuffled_wheel(wheel: wp.Wheel, rng: random.Random) -> wp.Wheel:
    """The null device: the text of every ring shuffled among its arcs (the geometry stays)."""
    rings = {}
    for r, items in wheel.rings.items():
        texts = [t for t, _, _ in items]
        rng.shuffle(texts)
        rings[r] = [(t, s, e) for t, (_, s, e) in zip(texts, items)]
    return wp.Wheel(rings)


def calibrate(ref: Reference, args, rng: random.Random) -> None:
    """The manuscript passes, a plain substitution of Old French fails: otherwise the sieve says nothing."""
    book, bounds, known = ref.counts, ref.bounds, ref.known
    own = metrics.measured(ref.text, known)
    print(f"manuscript itself: measures in range {len(metrics.inside(own, bounds))}/{len(bounds)} (must be nearly all)")
    lang = Language(args.lang, "medieval")
    plain = plain_words(lang, args.words, rng)
    glyphs = [g for g, _ in Counter(g for paragraph in ref.text for line in paragraph for w in line for g in w).most_common()]
    letters = sorted({c for w in plain for c in w})
    rng.shuffle(glyphs)
    key = {l: glyphs[i % len(glyphs)] for i, l in enumerate(letters)}
    subst = metrics.in_lines_of_b([tuple(key[c] for c in w) for w in plain])
    counts = count_kinds(subst)
    print(f"Old French by plain substitution over the {len(glyphs)} glyphs of the reference: endings x{counts['endings'] / max(1, book['endings']):.2f}, frames x{counts['frames'] / max(1, book['frames']):.2f}, measures in range {len(metrics.inside(metrics.measured(subst, known), bounds))}/{len(bounds)} (must be few)")
    wheel = wp.Wheel(kolo.load_rings())
    for cuts_name in ("23", "23+12", "23+34"):
        line = sieve(wheel, wp.Program(2, ("below",), "proj_below"), CUTS[cuts_name], plain, book, bounds, known, args, rng)
        print(f"known program k2 below proj_below, cuts {cuts_name}: endings x{line['endings_ratio']:.2f}, frames x{line['frames_ratio']:.2f}, cover {line['cover']:.0%}, " + (f"measures in range {line['inside']}/{line['measures']} (null {line['null_inside']}), book words {line['known_share']:.1%} (null {line['null_known_share']:.1%})" if "inside" in line else "PUT OUT by the counts: the sieve is wrong"))


def write_status(args, k: int, n: int, program: str, run_started: float, run_done: int, records: list[dict]) -> None:
    """data/lamac_status/<job>.txt in the head form the overview reads: the program as the phase, programs per
    second as the speed, minutes left from the programs done in this run; below, how the sieve goes so far."""
    now = time.time()
    speed = run_done / max(1e-9, now - run_started)
    left = f"{(n - k) / speed / 60:.0f} min" if run_done else "?"
    head = f"{args.checkpoint.stem} @{lamac.machine_name()}  sito {k + 1}/{n} {program}  {100 * k / max(1, n):.0f}%  {speed:,.2f} tahů/s  zbývá {left}  běží {(now - run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    measured = [r for r in records if "inside" in r]
    judged = [r for r in measured if r.get("gain") is not None]
    best = max(judged, key=ranking_key, default=None)
    summary = f"hotových fází: programů {len(records)}, s mírami {len(measured)}, vyřazeno počty {len(records) - len(measured)}, nula selhala {len(measured) - len(judged)}"
    verdict = f"co to znamená: nejlepší zatím {best['program']}: zisk {best['gain']:+d} měr nad nulou, slov knihy {best['known_share']:.1%} proti nule {best['null_known_share']:.1%}" if best else "co to znamená: zatím nic k posouzení"
    if args.plant:
        verdict = "co to znamená: " + plant_verdict(records, args.plant)
    lamac.put_status(args.checkpoint.stem, f"{head}\n{summary}\n{verdict}\n", args.status_dir, force=k + 1 >= n)


def save(path: Path, records: list[dict], finished: bool, started_at: str) -> None:
    """Into the store at most once a minute (lamac.PUSH_EVERY) and at the end or on a stop; onto the disk only
    at the end, on a clean stop, or without a store."""
    force = finished or lamac.stop_requested() or lamac.remote_store() is None
    if not lamac.push_due(path.stem, force):
        return
    lamac.yield_to_holder(path, started_at)
    data = json.dumps({"records": records, "finished": finished, "done": {}, "plant": PLANT}, ensure_ascii=False).encode()
    if force:
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(data)
        tmp.replace(path)
    lamac.push_checkpoint_bytes(path.stem, data, force=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--programs", default=None, help="jsonl of programs, a path or a file name (beside VOYNICH_PROGRAMS, in data/, else downloaded from the store); left out: VOYNICH_PROGRAMS or data/wheel_programs_list.jsonl; `smoke` = one known program")
    p.add_argument("--tag", default=None, help="the list a tagged run goes over (v2): the job's name ends in _<tag>, every record carries it as `list`")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--cuts", choices=list(CUTS), default="23")
    p.add_argument("--words", type=int, default=3000, help="words of plain text, about six pages")
    p.add_argument("--keys", type=int, default=2, help="random keys per program beside the one by frequency")
    p.add_argument("--ratio", type=float, default=2.0, help="a program that makes more kinds of endings or frames than this many times the manuscript's is out before the measures")
    p.add_argument("--min-ratio", type=float, default=0.2, help="and one that makes fewer kinds than this share of the manuscript's is out as degenerate (one glyph over and over; a key narrows the kinds a little, not to a fifth)")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--calibrate", action="store_true")
    p.add_argument("--plant", default=None, metavar="PROGRAM", help="integration test: the book is our own text enciphered by this program (e.g. 'k2 below proj_below'); the sieve must rank it first")
    p.add_argument("--homophones", type=int, choices=(1, 2, 3), default=1, help="items of the start ring per letter, taken from the ring's repeated texts (1 = one item per letter, today's sieve)")
    p.add_argument("--choose", choices=CHOOSE, default="cycle", help="which item of its slot a letter takes: cycle (round robin), prev (by the previous plaintext letter), pos (first / middle / last in the word)")
    p.add_argument("--bench", choices=canon.ORDERS, default=canon.DEFAULT_ORDER, help="the order of a bench gallows in the alphabet of the wheel: tee = gallows e e (ckh -> k e e)")
    p.add_argument("--sh", choices=("glyph", *canon.SH_LETTERS), default="glyph", help="sh as one glyph (the runs before 19 Oct) or as the bench with s, r or d in the order of --bench; needs a --tag naming it (shs_tee)")
    p.add_argument("--checkpoint", type=Path, default=None, help=f"its name must end in {MEASURE_MARK} (the version of the measures), so records of another version never share a job")
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    args = p.parse_args()
    if args.homophones > 1 and not args.tag:
        p.error("--homophones needs a --tag (e.g. h2cycle), so the job and checkpoint differ from the plain run of the same programs")
    if args.sh != "glyph" and not (args.tag and {f"sh{args.sh}", args.bench} <= set(args.tag.split("_"))):
        p.error(f"--sh {args.sh} needs a --tag with sh{args.sh} and {args.bench} (e.g. sh{args.sh}_{args.bench}), so the job and checkpoint of this reading differ from every other")
    if args.checkpoint and not args.checkpoint.stem.endswith(MEASURE_MARK):
        p.error(f"the checkpoint {args.checkpoint.name} lacks the mark of the measures {MEASURE_MARK} (records v{RECORD_VERSION}: both texts in the alphabet of the wheel)")
    return args


if __name__ == "__main__":
    main()
