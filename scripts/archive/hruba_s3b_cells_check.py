"""
Cell occupancy of one s3b prevword program on the manuscript against draws of the null regrouped_cells: the cells
the program writes into and how many written places each holds, the piece types per cell, and for K draws of the
null the cells it fills and how far from the program's counts; with ANNEAL also the null's bits per draw (the
gain's spread over draws). Arguments: PROGRAM K ANNEAL(0/1) then the job's own lamac_hruba arguments.
Run from data/.
"""
import sys
import time
import random
import argparse
import statistics
from collections import Counter

import lamac
import lamac_kolo as kolo
import lamac_sito as sito
import lamac_hruba as hruba
import wheel_programs as wp
from language_model import Language

program, K, anneal = sys.argv[1], int(sys.argv[2]), sys.argv[3] == "1"
sys.argv = ["lamac_hruba.py"] + sys.argv[4:]
args = hruba.parse_args()
tagged = lamac.page_lines(args.hand, args.sample, random.Random(11))
pages = [w[0][1:] for w in tagged]
lines = [w[1:] for w in tagged]
wheel = wp.Wheel(kolo.load_rings())
lang = Language(args.lang, "medieval")
drop = lamac.unigram_entropy(lang)
rule = hruba.turn_rule_of(args)
reading = hruba.reading_of(args)
text = [[hruba.word_readings(w, reading) for w in ws] for ws in lines]
text, indicators = hruba.split_indicators(text, rule)
rel = hruba.relative_turns(text, indicators, rule, hruba.row_places(wheel.rings))
prog = sito.parse_program(program)
device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), reading, args.foreign, args.cells)
cut = [[device.cut(w) for w in ws] for ws in text]
word_turns = hruba.fixed_word_turns(device, cut, pages, args.state, rel)
offset, turn_cover = hruba.best_offset(device, cut, rel)

types, target, per_cell = Counter(), Counter(), {}
for row, trow in zip(cut, word_turns):
    for ps, t in zip(row, trow):
        for p in ps if t is not None else ():
            i = device.by_turn[t % kolo.TURNS].get(p)
            if i is not None:
                types[p] += 1
                z = device.sign_of[i]
                target[z] += 1
                per_cell.setdefault(z, Counter())[p] += 1
written = sum(target.values())
print(f"{program}: offset {offset}, turn cover {turn_cover:.3f}, written {written}, piece types written {len(types)}, cells used {len(target)} of {len(device.signs)} signs")
print("program cells (written places, piece types: top pieces):")
for z, n in target.most_common():
    top = ", ".join(f"{p}:{c}" for p, c in per_cell[z].most_common())
    print(f"   {z:>6} {n:5} ({n / written:5.1%})  types {len(per_cell[z]):3}  {top}")
print("piece types by count:", ", ".join(f"{p}:{c}" for p, c in types.most_common(25)))

if anneal:
    job = kolo.WheelJob(argparse.Namespace(**vars(args) | {"checkpoint": None, "status_dir": None}), lang, drop, device, {0: 0})
    job.state = {"done": {}, "phase": None}
    t0 = time.time()
    bw, *_ = hruba.anneal_at_rule_turns(job, "p:states", device, cut, rel)
    f = hruba.s3_fields(job, device, cut, word_turns, bw)
    print(f"program bits {bw:.3f} | s3 as the job (seed 1000): letters {f['letters']:.3f} regrouped {f['letters_null']:.3f} gain {f['gain']:+.3f} | {time.time() - t0:.0f} s", flush=True)

nulls, used, dev = [], [], []
for k in range(K):
    seed = 1000 + k
    g = hruba.regrouped_cells(device, cut, word_turns, random.Random(seed))
    filled = Counter()
    for p, z in g.items():
        filled[z] += types[p]
    over = sum(abs(filled[z] - target[z]) for z in target) / 2
    used.append(len(filled))
    dev.append(over / written)
    line = f"   draw seed {seed}: cells filled {len(filled)}, misplaced {over:.0f} ({over / written:.1%}), largest cell {max(filled.values())} vs program {max(target.values())}"
    groups = {z: sorted((p for p in g if g[p] == z), key=lambda p: -types[p])[:3] for z in target}
    line += " | " + "; ".join(f"{z}: {' '.join(ps)}" for z, ps in groups.items())
    if anneal:
        items = hruba.items_at_turns(device, cut, word_turns, g)
        bits, _, _, sc = job.anneal_wheel(f"p:regrouped{k}", items, 1, {0: 0}, hruba.FixedTurns(device), job.floor, seed_name="p:states")
        n, drops = sc.n, sc.n - written
        ln = (bits * n - drops * job.drop_cost) / max(1, written)
        nulls.append(ln)
        line += f" | regrouped {ln:.3f} gain {ln - f['letters']:+.3f}"
    print(line, flush=True)
print(f"SUMMARY cells program {len(target)}, null filled {min(used)}..{max(used)}, misplaced share median {statistics.median(dev):.1%} max {max(dev):.1%}")
if nulls:
    gains = sorted(x - f["letters"] for x in nulls)
    print(f"SUMMARY null over {K} draws: regrouped mean {statistics.mean(nulls):.3f} sd {statistics.pstdev(nulls):.3f}; gain median {gains[len(gains) // 2]:+.3f} min {gains[0]:+.3f} max {gains[-1]:+.3f}; job's draw (seed 1000) {nulls[0] - f['letters']:+.3f}")
