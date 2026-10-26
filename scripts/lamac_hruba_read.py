"""
The second stage of the brute force (lamac_hruba.py ranks the programs of wheel_programs with a short anneal): ONE
program read in full, the key, the turns and the language model, and the pages it gives printed as text to read.

Question   what does the manuscript say when this program of the wheel and a key read it, and does the program read
           it better than the same program on a wheel whose rings are shuffled?
Reading    as lamac_hruba (the canon, alphabet of units; fingerprints.piece_readings): the manuscript and every piece
           of the program's table read with every reading of a word an alternative, k and t apart, p and f apart
           unless --merge-pf, the a family one unit, sh a bench with s, r or d, a bench with a tall glyph in all three
           orders, a bare c e or a begun bench; --sh glyph is the reading before 20 Oct. A word is cut in the reading
           the program's pieces compose.
Turns      as lamac_hruba s2: per page the offset under which the program writes most of the page's pieces, a
           line's turn the offset plus its order on the page; the key alone is annealed (the null finds its own).
           --turns indicator / prevword --step K [--direction -1] [--indicator word] as lamac_hruba (see Turns
           there): the line's first unit is its indicator, out of the text, and sets the turn of the line's words
           (+ K per word, or the last unit of the word before + K), one offset for the text; the tag carries the
           rule (shbench_open_s2_cap1_ind_k2). The plant then enciphers by the rule (--plant-errors R: the
           scribe's slips) and its plain chunks are printed under the reading, a chunk left out in brackets.
           --plant-foreign F as lamac_hruba (see Plant there): a share F of the plant's pieces a manuscript chunk
           the program does not write at that turn, carrying no letter; the tag carries it (for40);
           --plant-foreign-mode insert the chunks between the letters' pieces instead (ins70); --plant-shape
           manuscript the plant in the manuscript's shape (msh), its plain letters printed per word.
Cells      as lamac_hruba s2: a letter is a sign (the four copies of a row place one cell, one-sign items of a
           ring by their sign, a word item its own); --cells item for a cell per item.
Score      kolo.WheelJob as lamac_hruba with the score s2: a piece no item writes at the line's turn writes nothing
           (the price of a drop; --foreign keep for the old free cell), the cap of a letter held over every cell of
           the key, swaps of two letters, the quarter of drops over the occurring signs. --moves annealing moves,
           --restarts chains (the best kept). Single = one key on the pieces without the wheel; null = the same
           program on the wheel with the texts of every ring shuffled; gain = null - program. --score s3 (tag
           s3) adds lamac_hruba's s3: the same written pieces regrouped, gain per written piece.
Control    --plant PROGRAM: the text is the language enciphered by that program (lamac_hruba.planted_lines: the
           sample's pages and line lengths, the key by use, the turn the page's offset plus the line's order) and
           read back by it; the key letters given back are counted (lamac_hruba.letters_back) and the plain text is
           printed under the reading. Without --program the plant is the program read.
Tag        --tag as lamac_hruba (lamac_hruba.tag_error): the reading, s2 and the cap (shbench_open_s2_cap1,
           shbench_open_s2_cap2), printed in the head so the runs without homophones and with them never mix.
Word link  (23 Oct 2026) the text read, every word the letters of its pieces, through word_link.judge (full band:
           3 windows a language): excess of word -> next word over the in-line permutation, diversity, class; for a
           control also the planted plain text, the same way.
Output     the numbers, the key (item of the start ring -> letter), then every page with its offset and its first
           --lines lines: the line in the wheel's alphabet (pieces joined by '.', words by spaces), under it the
           text read ('->'), under that the planted text ('=') for a control.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_hruba_read.py --plant "k3 prev whole + next next proj_above" --lang latin --tag shbench_open_s2_cap2 > lamac_hruba_read_plant_latin_s2_cap2_run.txt
PYTHONPATH=../scripts python ../scripts/lamac_hruba_read.py --program "k3 prev whole + next next proj_above" --lang latin --cap 1 --tag shbench_open_s2_cap1
PYTHONPATH=../scripts python ../scripts/lamac_hruba_read.py --turns prevword --step 1 --plant "k3 prev whole + next next proj_above" --plant-errors 0.04 --lang latin --cap 1 --tag shbench_open_s2_cap1_prevword_k1
"""

from __future__ import annotations

import sys
import time
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import lamac_hruba as hruba  # noqa: E402
import word_link as wl  # noqa: E402
import canon_alphabet as canon  # noqa: E402
import wheel_programs as wp  # noqa: E402
from language_model import Language  # noqa: E402


def main() -> None:
    args = parse_args()
    started = time.time()
    reading = hruba.reading_of(args)
    tagged = lamac.page_lines(args.hand, args.sample, random.Random(11))
    pages = [words[0][1:] for words in tagged]
    written = [words[1:] for words in tagged]
    wheel = wp.Wheel(kolo.load_rings())
    prog = sito.parse_program(args.program)
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)

    rule = hruba.turn_rule_of(args)
    planted_key: dict[str, tuple[int, ...]] = {}
    plain_lines: list[list[str]] = []
    nulls = hruba.foreign_pieces_of(args, wheel, sito.parse_program(args.plant), written) if args.plant else None
    if args.plant and args.plant_shape == "manuscript":
        written, planted_key, plain_lines = hruba.planted_lines_manuscript(wheel, sito.parse_program(args.plant), pages, written, lang, random.Random(1011), args.cells, rule, args.plant_errors, nulls, args.plant_error_kind)
    elif args.plant and rule:
        written, planted_key, plain_lines = hruba.planted_lines_by_rule(wheel, sito.parse_program(args.plant), written, lang, random.Random(1011), args.cells, rule, args.plant_errors, nulls)
    elif args.plant:
        written, planted_key = hruba.planted_lines(wheel, sito.parse_program(args.plant), pages, written, lang, random.Random(1011), args.cells, nulls)
        plain_lines = planted_plain(lang, tagged, planted_key)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), reading, args.foreign, args.cells)
    text = [[hruba.word_readings(w, reading) for w in words] for words in written]
    indicators: list[str | None] = [None] * len(text)
    rel = None
    if rule:
        text, indicators = hruba.split_indicators(text, rule)
        rel = hruba.relative_turns(text, indicators, rule, hruba.row_places(wheel.rings), hruba.rule_places(wheel.rings, rule))
    cut = [[device.cut(w) for w in words] for words in text]
    n_pieces = sum(len(ps) for row in cut for ps in row)
    covered = sum(1 for row in cut for ps in row for p in ps if p in device.item_of)
    source = f"the language {args.lang} enciphered by {args.plant}" if args.plant else f"hand {args.hand}"
    print(f"{source}: {len(written)} lines on {len(set(pages))} pages, {sum(len(r) for r in written)} words, {n_pieces} pieces, {covered / max(1, n_pieces):.0%} of them pieces of the program")
    turned = "turns per page by coverage" if not rule else hruba.describe_rule(rule)
    errors = f"; scribe's errors {args.plant_errors:.0%} of the chunks" if args.plant_errors else ""
    errors += f"; {args.plant_foreign:.0%} of the plant's pieces foreign ({args.plant_foreign_mode})" if args.plant_foreign else ""
    print(f"run {args.tag}; {turned}{errors}; program {args.program}: {len(device.pieces)} pieces, turn {'matters' if device.turn_matters else 'does not matter'}; reading sh {args.sh}, bench order {args.bench_order}, p and f {'merged' if args.merge_pf else 'apart'}, foreign pieces {args.foreign}, key cells per {args.cells}; language {args.lang}; {args.moves} moves x {args.restarts} chains", flush=True)

    job = wheel_job(args, lang, drop_cost, device)
    b1 = job.anneal("read:single", [[(0, ps) for ps in row] for row in cut], 1, set(), job.floor)[0]
    if rel is None:
        chains = [hruba.anneal_at_coverage_turns(job, f"read:states{k}", device, cut, pages, "pageline") for k in range(args.restarts)]
        bits, line_turns, key, sc = min(chains, key=lambda chain: chain[0])
        turns = [[t] * len(row) for t, row in zip(line_turns, cut)]
        null = hruba.anneal_at_coverage_turns(job, "read:null0", device.shuffled(random.Random(1000)), cut, pages, "pageline")[0]
    else:
        offset, turn_cover = hruba.best_offset(device, cut, rel)
        print(f"offset of the beak {offset}: the program writes {turn_cover:.0%} of the pieces at the rule's turns; {sum(t for row in hruba.turned_words(rel) for t in row) / max(1, sum(len(r) for r in rel)):.0%} of the words have a turn")
        chains = [hruba.anneal_at_rule_turns(job, f"read:states{k}", device, cut, rel) for k in range(args.restarts)]
        bits, _, turns, key, sc = min(chains, key=lambda chain: chain[0])
        null = hruba.anneal_at_rule_turns(job, "read:null0", device.shuffled(random.Random(1000)), cut, rel)[0]
    _, share = lang.segment(sc.stream(), min_len=5)
    s3 = ""
    if args.score == "s3":
        word_turns = hruba.fixed_word_turns(device, cut, pages, "pageline", rel)
        f = hruba.s3_fields(job, device, cut, word_turns, bits)
        s3 = f"\ns3: written {f['written']} ({f['turn_written']:.0%}) | letters {f['letters']:.3f} per written piece, regrouped {f['letters_null']:.3f} | gain {f['gain']:+.3f}"
    elif args.score == "s3c":
        word_turns = hruba.fixed_word_turns(device, cut, pages, "pageline", rel)
        f = hruba.s3c_fields(job, device, cut, word_turns, bits, hruba.null_draws(args))
        verdict = f" UNMEASURABLE (overlap above {hruba.S3C_MAX_OVERLAP})" if f["null_overlap"] > hruba.S3C_MAX_OVERLAP else ""
        s3 = f"\ns3c: written {f['written']} ({f['turn_written']:.0%}) | letters {f['letters']:.3f} per written piece, exact null {f['letters_null']:.3f} over {f['null_draws']} draws | gain {f['gain']:+.3f} sd {f['gain_sd']:.3f} | null overlap {f['null_overlap']:.2f}{verdict}"

    print(f"\nsingle {b1:.3f} | program {bits:.3f} (chains {' '.join(f'{c[0]:.3f}' for c in chains)}) | null {null:.3f} | gain over the shuffled wheel {null - bits:+.3f} | vs single {b1 - bits:+.3f} | lexicon {share:.2f}{s3}")
    print(wl.describe(wl.judge(hruba.read_lines(cut, turns, sc))))
    if args.plant:
        right, of = hruba.letters_back(device, planted_key, key)
        print(f"PLANT {args.plant}: key letters back {right}/{of}")
        if plain_lines:
            print(f"planted plain text: {wl.describe(wl.judge(plain_lines))}")
    print_key(device, key, lamac.occurring(sc.by_out))
    print_pages(pages, cut, sc, turns, indicators, plain_lines, args.lines)
    print(f"\n{time.time() - started:.0f} s for the program")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--program", default=None, help="the program to read, as wheel_programs prints it (e.g. 'k3 prev whole + next next proj_above'); the plant when omitted")
    p.add_argument("--plant", default=None, metavar="PROGRAM", help="the control: the text is the language enciphered by this program")
    p.add_argument("--tag", default=None, help="the run's name as lamac_hruba requires it: reading, s2 and cap, e.g. shbench_open_s2_cap2")
    p.add_argument("--lang", default="latin")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=6, help="pages")
    p.add_argument("--moves", type=int, default=1000000)
    p.add_argument("--restarts", type=int, default=2, help="annealing chains of the program, the best kept")
    p.add_argument("--lines", type=int, default=10, help="lines printed of every page")
    p.add_argument("--cap", type=int, default=2)
    p.add_argument("--sh", choices=("bench", "glyph"), default="bench")
    p.add_argument("--bench-order", choices=("open", "fixed"), default="open")
    p.add_argument("--merge-pf", action="store_true")
    p.add_argument("--cells", choices=("sign", "item"), default="sign", help="the key cell of a start item: its sign (lamac_hruba.item_cells) or the item (before 20 Oct)")
    p.add_argument("--foreign", choices=("drop", "keep"), default="drop", help="a piece no item writes at the line's turn: drop (no cell, the price of a drop) or keep (the free cell before 20 Oct)")
    hruba.add_turn_arguments(p)
    hruba.add_score_arguments(p)
    args = p.parse_args()
    args.program = args.program or args.plant
    if not args.program:
        p.error("--program or --plant")
    if args.sh == "glyph" and (args.bench_order != "open" or args.merge_pf):
        p.error("--bench-order and --merge-pf belong to the canon reading")
    error = hruba.turn_error(args) or hruba.tag_error(args)
    if error:
        p.error(error)
    return args


def wheel_job(args: argparse.Namespace, lang: Language, drop_cost: float, device: hruba.ProgramDevice) -> kolo.WheelJob:
    """kolo.WheelJob with the settings of lamac_hruba (swaps, the drop quarter of the occurring signs, the cap), no checkpoint."""
    job_args = argparse.Namespace(**vars(args))
    job_args.checkpoint, job_args.status_dir, job_args.state, job_args.part, job_args.draws, job_args.control_draws = None, None, "pageline", "rukopis", 1, 1
    job_args.variant, job_args.bench, job_args.tie_cost, job_args.control_deviation, job_args.null, job_args.freq_cost = "hruba", "sign", 0.5, 0.4, "random", 0.0
    job_args.mode, job_args.step, job_args.row12, job_args.click = "shift", 0, "r", "row"
    job = kolo.WheelJob(job_args, lang, drop_cost, device, {0: 0})
    job.name = f"hruba_read_{args.lang}"
    job.state = {"done": {}, "phase": None}
    return job


def planted_plain(lang: Language, tagged: list[list[str]], key: dict[str, tuple[int, ...]]) -> list[list[str]]:
    """The plain words of the plant per line, the draw lamac_hruba.planted_lines makes first, letters without an item left out."""
    lengths = [len(words) - 1 for words in tagged]
    plain = sito.plain_words(lang, sum(lengths), random.Random(1011))
    out, at = [], 0
    for n in lengths:
        words = ["".join(c for c in w if c in key) for w in plain[at : at + n]]
        out.append([w for w in words if w])
        at += n
    return out


def print_key(device: hruba.ProgramDevice, key: dict, occurring: set[str]) -> None:
    """The letter of every key cell of the start ring that writes a piece of the text (a sign z:<sign>, a word item by its text), by letter."""
    ring = device.wheel.rings[device.program.start]
    used = sorted((z for z in device.signs if z in occurring), key=lambda z: (key[z], z))
    text = {z: shown(z[2:] if z.startswith("z:") else ring[int(z[1:])][0]) for z in used}
    print(f"key ({len(used)} of {len(device.signs)} cells of ring {device.program.start} write a piece of the text; cell -> letter): " + "  ".join(f"{text[z]}->{key[z] or '_'}" for z in used))


def print_pages(pages: list[str], cut: list[list[list[str]]], sc: kolo.WheelScorer, turns: list[list[int | None]], indicators: list[str | None], plain_lines: list[list[str]], n_lines: int) -> None:
    """
    Every page's first lines (`turns` per word, None for a word the rule gives no turn, read as ?): the
    manuscript in the wheel's alphabet, the indicator in brackets before it, the text read under it, the
    plant's plain text under that.
    """
    at = 0
    on_page: Counter[str] = Counter()
    for li, (page, row) in enumerate(zip(pages, cut)):
        if on_page[page] == 0:
            first = next((t for t in turns[li] if t is not None), None)
            print(f"\n== page {page}, turn of its first word {first}")
        on_page[page] += 1
        words, k = [], at
        for ps, t in zip(row, turns[li]):
            if t is None:
                words.append("?")
                continue
            words.append("".join(sc.out[k : k + len(ps)]) or "_")
            k += len(ps)
        if on_page[page] <= n_lines:
            mark = "" if indicators[li] is None else f"[{shown(indicators[li])}] "
            print("   " + mark + " ".join(".".join(shown(p) for p in ps) for ps in row))
            print("   -> " + " ".join(words))
            if plain_lines:
                print("   =  " + " ".join(plain_lines[li]))
        at = k


def shown(piece: str) -> str:
    """A piece in the wheel's alphabet as text: a numbered sign back as @N;."""
    return "".join(f"@{ord(c) - canon.PRIVATE_USE};" if ord(c) >= canon.PRIVATE_USE else c for c in piece)


if __name__ == "__main__":
    main()
