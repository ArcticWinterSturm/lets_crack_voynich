"""
The s3c score (lamac_hruba --score s3c) of named programs on the manuscript, as a job of the brute force scores
them: the sample, the reading, the rule of turns and the shuffled text of the job's own arguments, the language
per program. Question: do the s3b candidates hold under the exact null with K draws? Null: exact_regroupings
of lamac_hruba (the program's fragments dealt out, every cell its count), K draws, the gain their mean; a
program whose null cannot leave its own grouping (overlap above S3C_MAX_OVERLAP) is UNMEASURABLE and gets no
score. Control: the plants of the s3c controls (lamac_hruba --plant, the same code). One program at a time.
Arguments: --candidate "LANG|PROGRAM" (repeated), then the job's lamac_hruba arguments with --score s3c.
Run from data/:
PYTHONPATH=../scripts python ../scripts/hruba_s3c_rescore.py --candidate "frm|k4 next above proj_above" --sh bench --bench-order open --moves 20000 --cap 1 --turns prevword --step 0 --score s3c --null-text shuffled --sample 18 --tag shbench_open_s3c_cap1_prevword_k0_nsh_s18
"""

import sys
import time
import random
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import lamac_hruba as hruba  # noqa: E402
import wheel_programs as wp  # noqa: E402
from language_model import Language  # noqa: E402


def main() -> None:
    own = argparse.ArgumentParser()
    own.add_argument("--candidate", action="append", required=True, help="LANG|PROGRAM")
    mine, rest = own.parse_known_args()
    candidates = [c.split("|", 1) for c in mine.candidate]
    wheel = wp.Wheel(kolo.load_rings())
    for lang_name in dict.fromkeys(lang for lang, _ in candidates):
        sys.argv = ["lamac_hruba.py", "--lang", lang_name, *rest]
        args = hruba.parse_args()
        if args.score != "s3c":
            raise SystemExit("--score s3c")
        lang = Language(args.lang, "medieval")
        drop_cost = lamac.unigram_entropy(lang)
        reading = hruba.reading_of(args)
        rule = hruba.turn_rule_of(args)
        tagged = lamac.page_lines(args.hand, args.sample, random.Random(11))
        pages = [words[0][1:] for words in tagged]
        text = [[hruba.word_readings(w, reading) for w in words[1:]] for words in tagged]
        rel, indicators = None, None
        if rule:
            text, indicators = hruba.split_indicators(text, rule)
            rel = hruba.relative_turns(text, indicators, rule, hruba.row_places(wheel.rings))
        null_text = None
        if args.null_text == "shuffled":
            shuffled = hruba.shuffled_words(text, random.Random(1009))
            null_text = (shuffled, hruba.relative_turns(shuffled, indicators, rule, hruba.row_places(wheel.rings)) if rule else None)
        print(f"== {args.lang}: {len(text)} lines on {len(set(pages))} pages, {args.tag}, {args.null_draws} draws, overlap at most {hruba.S3C_MAX_OVERLAP}", flush=True)
        for _, name in (c for c in candidates if c[0] == lang_name):
            print(score_one(args, wheel, lang, drop_cost, reading, pages, text, rel, null_text, name), flush=True)


def score_one(args, wheel, lang, drop_cost, reading, pages, text, rel, null_text, name: str) -> str:
    """One program's s3c line, as lamac_hruba main scores it (cover and written as there, unmeasurable before any anneal)."""
    started = time.time()
    prog = sito.parse_program(name)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), reading, args.foreign, args.cells)
    cut = [[device.cut(w) for w in words] for words in text]
    n_pieces = sum(len(ps) for row in cut for ps in row)
    cover = sum(1 for row in cut for ps in row for p in ps if p in device.item_of) / max(1, n_pieces)
    word_turns = hruba.fixed_word_turns(device, cut, pages, args.state, rel)
    written = hruba.written_pieces(device, cut, word_turns)
    head = f"   {name:<58} tm {device.turn_matters!s:<5} cover {cover:.3f} written {written:6}"
    texts = [(cut, word_turns)]
    if null_text is not None:
        shuffled_cut = [[device.cut(w) for w in words] for words in null_text[0]]
        texts.append((shuffled_cut, hruba.fixed_word_turns(device, shuffled_cut, pages, args.state, null_text[1])))
    overlaps = [hruba.exact_regroupings(device, c, t, args.null_draws)[1] for c, t in texts]
    over = " / ".join(f"{x:.2f}" for x in overlaps)
    if max(overlaps) > hruba.S3C_MAX_OVERLAP:
        return f"{head} | overlap {over} | UNMEASURABLE"
    job_args = argparse.Namespace(**vars(args))
    job_args.checkpoint = None
    job_args.status_dir = None
    job = kolo.WheelJob(job_args, lang, drop_cost, device, {0: 0})
    job.state = {"done": {}, "phase": None}
    f = hruba.score_program(job, device, cut, pages, args.state, rel, "s3c")[0]
    line = f"{head} | overlap {over} | gain {f['gain']:+.3f} sd {f['gain_sd']:.3f}"
    if null_text is not None:
        f |= hruba.shuffled_fields(job, device, null_text, pages, args.state, f["gain"], "s3c")
        line += f" | shuffled {f['gain_shuffled']:+.3f} sd {f['gain_shuffled_sd']:.3f} | diff {f['gain_diff']:+.3f} | rank {hruba.ranking_score(f):+.3f}"
    return f"{line} | {time.time() - started:.0f} s"


if __name__ == "__main__":
    main()
