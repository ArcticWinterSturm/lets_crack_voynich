"""
Brute force over the procedures of wheel_programs.py (RemoteFox, 14 Oct 2026: "hrubá síla vymrdá řešení"): every
distinct table a program gives becomes a device for the wheel breaker, scored on the manuscript with a short
annealing, and the list is ranked. Runs in shards for the queue (--shard i --shards n).

Per program  the pieces of the table (all turns); the text (6 pages, hands 2 and 3) cut greedily longest-first into
             them; a piece at the line's turn -> the start item (first start item that writes it at that turn) ->
             one key item -> 0 or 1 letter; the turn per page (offset), per line (offset + line order), or
             nothing when the program never crosses the seam. Skipped when fewer than --min-cover of the text's
             pieces are pieces of the table.
Score        bits per piece (kolo.WheelJob), --moves annealing moves, against ONE null: the same program on the
             wheel with the texts of every ring shuffled among its arcs (the null of the theory breaker; a mere
             relabeling of items the key absorbs, a relabeling per turn is freer than the program). The null's
             pieces differ from the program's, so the null cuts the text its own way. Gain = null - program. Written as one line per program to the run
             file; lamac_hruba_rank.py sorts the shards. The winners then get the full run with the control
             through lamac_teorie-like settings.

Source     the list of programs (--programs, else VOYNICH_PROGRAMS, else wheel_programs_list.jsonl in data/; 19 MB,
             on every machine), the shard's programs by the same modulo split as the tables file, each program's
             table built right before it is annealed (25 ms); --tables reads the prebuilt tables of a tagged round
             instead (v2). The list and the tables file hold the programs in the same order (checked 15 Oct 2026
             over all 111 859 lines), so a shard's programs are the same from either.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_hruba.py --shard 0 --shards 480 --lang ofr --checkpoint checkpoints/hruba_0of480_ofr.json > lamac_hruba_0of480_ofr_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import wheel_programs as wp  # noqa: E402
from lines import GLYPHS  # noqa: E402
from language_model import Language  # noqa: E402


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    tagged = lamac.page_lines(args.hand, args.sample, rng)
    pages = [words[0][1:] for words in tagged]
    lines = [words[1:] for words in tagged]
    wheel = wp.Wheel(kolo.load_rings())
    mine, n_tables = shard_programs(args)
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    glyph_lines = [[tuple(GLYPHS.findall(w)) for w in words] for words in lines]
    n_glyphs = sum(len(w) for row in glyph_lines for w in row)
    print(f"ruka {args.hand}: {len(lines)} řádků na {len(set(pages))} stránkách, {n_glyphs} glyfů; tabulek celkem {n_tables}, v tomhle střípku {len(mine)}; jazyk {args.lang}; {args.moves} tahů na program, otočení {args.state}")
    sys.stdout.flush()
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
    records = json.loads(args.checkpoint.read_text()).get("records", []) if args.checkpoint and args.checkpoint.exists() else []
    done = {r["program"] for r in records}
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    if args.checkpoint:
        lamac.yield_to_older_holder(args.checkpoint, started_at)
    lamac.install_stop()
    run_started, run_done = time.time(), 0
    for k, (prog, key) in enumerate(mine):
        if lamac.stop_requested():
            print("   zastaveno na požádání mezi programy, checkpoint uložen", flush=True)
            sys.exit(lamac.STOPPED)
        name = str(prog)
        if name in done:
            continue
        if args.checkpoint:
            write_status(args, k, len(mine), name, run_started, run_done, records)
        run_done += 1
        device = ProgramDevice(wheel, prog, key if key is not None else table_key(wheel, prog))
        items = [[(li, device.cut(w)) for w in words] for li, words in enumerate(lines)]
        n_pieces = sum(len(ps) for row in items for _, ps in row)
        covered = sum(1 for row in items for _, ps in row for p in ps if p in device.item_of)
        cover = covered / max(1, n_pieces)
        line = {"program": name, "start": prog.start, "turn_matters": device.turn_matters, "pieces": len(device.pieces), "cover": round(cover, 3)}
        if cover < args.min_cover:
            line["skipped"] = "málo kusů"
            record(args, records, line, started_at)
            continue
        state_of_line = line_states(args.state, pages, len(lines), device.turn_matters)
        n_states = max(state_of_line) + 1
        items = [[(state_of_line[li], ps) for _, ps in row] for li, row in enumerate(items)]
        job_args = argparse.Namespace(**vars(args))
        job_args.checkpoint = None
        job_args.status_dir = None
        job = kolo.WheelJob(job_args, lang, drop_cost, device, {s: 0 for s in range(n_states)})
        job.pages = kolo.page_groups(pages) if args.state == "pageline" and device.turn_matters else None
        job.name = f"hruba_{args.shard}of{args.shards}_{args.lang}" + (f"_{args.tag}" if args.tag else "")
        job.state = {"done": {}, "phase": None}
        started = time.time()
        single = [[(0, ps) for _, ps in row] for row in items]
        b1 = job.anneal("p:single", single, 1, set(), job.floor)[0]
        bw, turns, key_found, sc = job.anneal_wheel("p:states", items, n_states, {s: 0 for s in range(n_states)}, device, job.floor)
        null = job.anneal_wheel("p:null0", items, n_states, {s: 0 for s in range(n_states)}, device.shuffled(random.Random(1000)), job.floor)[0]
        pieces, share = lang.segment(sc.stream(), min_len=5)
        line.update({"single": round(b1, 3), "program_bits": round(bw, 3), "null": round(null, 3), "gain": round(null - bw, 3), "vs_single": round(b1 - bw, 3), "lexicon": round(share, 3), "seconds": round(time.time() - started), "turns": Counter(turns).most_common(3)})
        record(args, records, line, started_at)
        print(f"   {name:<60} krytí {cover:.0%} | bez {b1:.3f} | program {bw:.3f} | nula {null:.3f} | zisk {null - bw:+.3f} | slovník {share:.2f} | {time.time() - started:.0f} s")
        sys.stdout.flush()
    if args.checkpoint:
        args.checkpoint.write_text(json.dumps({"records": records, "finished": True, "done": {}}, ensure_ascii=False))
        lamac.push_checkpoint(args.checkpoint)
        write_status(args, len(mine), len(mine), "hotovo", run_started, run_done, records, final=True)
    print("hotovo")


def shard_programs(args: argparse.Namespace) -> tuple[list[tuple[wp.Program, tuple | None]], int]:
    """
    The shard's (program, table) pairs and the programs in the whole source: from the list of programs with the
    table left None (built when its turn comes, so a shard never holds them all), or from a tables file
    (--tables, a tagged round) with the prebuilt tables.
    """
    if args.tables:
        source = Path(args.tables)
        if not source.exists():
            raise FileNotFoundError(f"{source}: no tables file here")
        return list(wp.read_tables(source, args.shard, args.shards)), wp.count_lines(source)

    source = sito.programs_file(args.programs)
    return [(prog, None) for prog in sito.read_programs(source, args.shard, args.shards)], wp.count_lines(source)


def table_key(wheel: wp.Wheel, prog: wp.Program) -> tuple:
    """The program's table as the tables file stores it: per turn, the piece of every start item."""
    return tuple(tuple(p for _, p in row) for row in wheel.table(prog))


def write_status(args: argparse.Namespace, k: int, n: int, program: str, run_started: float, run_done: int, records: list[dict], final: bool = False) -> None:
    """The status of the shard in the head form the overview reads: the program being annealed as the phase,
    the percent and the minutes left of the shard (programs done against the programs of the shard, at the
    pace of this run, skipped ones counted), not of the program's own anneal; below, the best program so far."""
    now = time.time()
    speed = run_done / max(1e-9, now - run_started)
    left = f"{(n - k) / speed / 60:.0f} min" if run_done else "?"
    head = f"{args.checkpoint.stem} @{lamac.machine_name()}  hruba {min(k + 1, n)}/{n} {program}  {100 * k / max(1, n):.0f}%  {speed:,.2f} tahů/s  zbývá {left}  běží {(now - run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    annealed = [r for r in records if "skipped" not in r]
    best = max(annealed, key=lambda r: min(r["gain"], r["vs_single"]), default=None)
    summary = f"hotových fází: programů {len(records)}, prožíháno {len(annealed)}, vynecháno pro malé krytí {len(records) - len(annealed)}"
    verdict = f"co to znamená: nejlepší zatím {best['program']}: zisk proti nule {best['gain']:+.2f}, proti čtení bez kola {best['vs_single']:+.2f}" if best else "co to znamená: zatím nic k posouzení"
    lamac.put_status(args.checkpoint.stem, f"{head}\n{summary}\n{verdict}\n", args.status_dir, force=final)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=6, help="pages")
    p.add_argument("--moves", type=int, default=20000)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--state", choices=("page", "pageline"), default="pageline")
    p.add_argument("--min-cover", type=float, default=0.4)
    p.add_argument("--programs", default=None, help="jsonl of programs; when missing here, VOYNICH_PROGRAMS or wheel_programs_list.jsonl in data/")
    p.add_argument("--tables", default=None, help="a prebuilt tables file to read instead of the list of programs (the second round: wheel_programs_tables_v2.jsonl)")
    p.add_argument("--tag", default=None, help="suffix of the job name, so a second round over other tables does not collide with the first (v2)")
    p.add_argument("--checkpoint", type=Path, default=None, help="JSON with the records so far; programs already in it are skipped")
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--draws", type=int, default=1)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", default="rukopis")
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null, args.freq_cost = "hruba", "sign", 1, 0.5, 0.4, "random", 0.0
    args.mode, args.step, args.row12, args.click = "shift", 0, "r", "row"
    return args


def record(args: argparse.Namespace, records: list[dict], line: dict, started_at: str) -> None:
    """One program's line into the checkpoint; the lock refreshed with it (a program takes minutes)."""
    records.append(line)
    if args.checkpoint:
        force = lamac.remote_store() is None or lamac.stop_requested()
        if not lamac.push_due(args.checkpoint.stem, force):
            return
        lamac.yield_to_older_holder(args.checkpoint, started_at)
        data = json.dumps({"records": records, "finished": False, "done": {}}, ensure_ascii=False).encode()
        if force:
            tmp = args.checkpoint.with_suffix(".tmp")
            tmp.write_bytes(data)
            tmp.replace(args.checkpoint)
        lamac.push_checkpoint_bytes(args.checkpoint.stem, data, force=True)


def line_states(state: str, pages: list[str], n_lines: int, turn_matters: bool) -> list[int]:
    if not turn_matters:
        return [0] * n_lines
    if state == "pageline":
        return list(range(n_lines))
    numbers: dict[str, int] = {}
    return [numbers.setdefault(name, len(numbers)) for name in pages]


class ProgramDevice:
    """A program's table as a device for kolo.WheelJob: piece -> start item at the turn -> symbol."""

    def __init__(self, wheel: wp.Wheel, program: wp.Program, table: tuple):
        self.wheel, self.program, self.table = wheel, program, table
        self.n_items = len(table[0])
        self.by_turn: list[dict[str, int]] = []
        for row in table:
            d: dict[str, int] = {}
            for i, piece in enumerate(row):
                if piece and piece not in d:
                    d[piece] = i
            self.by_turn.append(d)
        self.turn_matters = any(self.by_turn[t] != self.by_turn[0] for t in range(1, kolo.TURNS))
        self.item_of = {p: i for d in self.by_turn for p, i in d.items()}
        self.pieces = sorted(self.item_of, key=lambda p: -len(GLYPHS.findall(p)))
        self.piece_glyphs = [tuple(GLYPHS.findall(p)) for p in self.pieces]
        self.signs = [f"i{i:02d}" for i in range(self.n_items)]
        self.cache: dict = {}

    def shuffled(self, rng: random.Random) -> ProgramDevice:
        """The null: the same program run on the wheel with the texts of every ring shuffled among that ring's arcs
        (the geometry and the program stay, what stands where does not), as the theory breaker's null. A mere
        relabeling of items the free key absorbs; an independent relabeling per turn gives the turn scan more
        freedom than the program has (measured 14 Oct: the null then beat every program by half a bit)."""
        rings = {}
        for r, items in self.wheel.rings.items():
            texts = [t for t, _, _ in items]
            rng.shuffle(texts)
            rings[r] = [(t, s, e) for t, (_, s, e) in zip(texts, items)]
        wheel = wp.Wheel(rings)
        return ProgramDevice(wheel, self.program, table_key(wheel, self.program))

    def cut(self, word: str) -> list[str]:
        glyphs = GLYPHS.findall(word)
        out, i = [], 0
        while i < len(glyphs):
            for piece, pg in zip(self.pieces, self.piece_glyphs):
                if tuple(glyphs[i:i + len(pg)]) == pg:
                    out.append(piece)
                    i += len(pg)
                    break
            else:
                out.append(glyphs[i])
                i += 1
        return out

    def map(self, piece: str, quarter: int, turn: int, k: int = 0, step: int = 0) -> tuple[list[str], int]:
        key = (piece, turn)
        if key in self.cache:
            return self.cache[key]
        i = self.by_turn[turn % kolo.TURNS].get(piece)
        self.cache[key] = ([piece], 0) if i is None else ([self.signs[i]], 3)
        return self.cache[key]


if __name__ == "__main__":
    main()
