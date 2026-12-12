# Study (d): a bytecode machine of the wheel and Wheel assembly

An idea of RemoteFox, 16 Oct 2026 ~05:00 (TODO, point d). A study only, nothing is run. A `cProfile` profile on aarch64 on the morning of 16 Oct under a load of 1.7× over the number of cores: wall 2.4 to 5× over CPU, hence **shares from the profile, absolute times from the queue records** (613,811 sieve records in `data/checkpoints/sito*.json`).

## 1. Where the time goes today

| script, unit | function | share |
|---|---|---|
| `lamac_sito.py`, program with measures (61 % of programs, median 4.1 s) | `metrics.measured` ×2 (program + null) | 68 % |
| | ↳ `lm_gain.evaluate` (`word_bigram_gain` + `core_gain.gain`) | 30 % |
| | ↳ `topic_locality.locality` / `cipher_family.traces` / the other ~30 measures | 11 / 7 / 20 % |
| | `encipher` ×4 (3 keys + null), of which `Wheel.run` | 30 %, 27 % |
| | `count_kinds`, `keys_for`, saving (push 1× per minute) | 2 %, 0.5 %, ~0 |
| `lamac_sito.py`, program eliminated by the gate (39 %, median 1.4 s) | `encipher` ×3 → `Wheel.run` | ~90 % |
| **sieve weighted, 3.05 s / program** | wheel (`Wheel.run`) / measures / rest | **39 / 56 / 5 %** |
| `lamac_hruba.py`, 1 program (392 s, 3 annealings × 20,000 moves; profile `--moves 3000`) | `Scorer.term` (`before` 125 s, `logp`) | 62 % |
| | `Scorer.touched` | 21 % |
| | other `try_changes`/`try_positions` (sum, genexpr) | 7 % |
| | move proposals, `render`, evidence | 6 % |
| | `Language.__init__` (1× per process) / wheel (`table_key`, `map`) | 3 % / **0.2 %** |
| `lamac_teorie.py`, `lamac.py` (~300 moves/s) | the same `lamac.Scorer` via `kolo.WheelJob`; not profiled separately | as hruba |
| `reverzni_solver.py --ladder` (323 to 970 s / run) | building the pool of recipes (`Wheel.run` over a list) 69 to 108 s, branches 43 to 58 s, `decompose` already on big-int bitsets | wheel ~35 to 55 % |

The cost of one `Wheel.run` (CPU, without profiler): `k2 · whole` 0.6 µs, `k4 facing prev whole` 12.5 µs (`nearest` is a linear `min`), `k2 below proj_below` 25.8 µs, `k1 below proj_above` 49.3 µs (proj walks the whole ring glyph by glyph). The number of distinct results per program is only items × turns: ≤ 68 × 17 = 1,156 (cut 2/3), ≤ 68 × 289 = 19,652 (two cuts); `encipher` calls ~12,700 of them per text, the sieve ~51,000 per program.

Annealing: a move = recomputation of ~650 trigram terms (`touched` × 2), each ~7 µs CPU in Python (walking `out[j]` back in `before`).

## 2. What a compiled core would cover

- **Wheel geometry** (`wheel_programs.Wheel`): everything is precomputable into tables `move[move][ring][item][turn] → item` and `emit[output][ring][item][turn] → glyphs` (rings of 51 / 68 / 31 / 35 items, 17 or 289 turns, 8 moves, 10 outputs: tens of kB). A "bytecode machine" is then a table interpreter, `nearest`, `at_angle`, proj are not computed at run time.
- Application of the key, choice of a homophone (`choose_item`: cycle / prev / pos), rewrites (`rewrite`: glyph, reverse, swap, beginning/ending), state instructions of the assembly (`rotate_after`, `rotate_by`, `counter`): everything O(1) over the tables and the array of glyph ids.
- **Annealing score** (`lamac.Scorer`, `kolo.WheelScorer`, the loop `anneal_wheel`): a flat array of letters + a `logp` table from `Language.prob` (~30³ floats); self-contained, ~400 lines of Python. Here is 90 % of the time of hruba/teorie.
- **Not**: the 36 measures of the sieve. They lie in ~5,000 lines (`facts` 255, `lm_gain` 128, `topic_locality` 208, `cipher_family` 281, `core_gain` 85, `machines_synthesis` 769, `machines_grille` 550, `machines_labels` 1,882, `machines_appended` 715) and each needs its own oracle.
- Staying in Python: the measures, nulls (building the shuffled wheel), `Language` (training, table export), the queue, checkpoints, listings.

## 3. Variants and cost

| variant | for what | speedup (Amdahl from the profile) | build / deploy to 8 machines | risk |
|---|---|---|---|---|
| (0) Python: memo `Wheel.run` + `findall` per (item, turn) in `encipher`/`keys_for` | sieve, solver | wheel 39 % → ~1 %: sieve **1.6×**; solver pool ~10× | nothing, bundle `.py` | none, the same function |
| (i) NumPy: the μ/λ grid in `lm_gain.evaluate` as a matrix (today 49 Python passes over events) | sieve | with (0): 3.05 → ~1.25 s, **2.4×** | nothing, numpy 2.5.3 is already there | argmin μ may skip on a tie: differential test of values |
| (ii) C via `ctypes` (cffi not needed, a call ~1 µs, hence the whole annealing in one call) | annealing, asm interpreter | the scorer itself: 1/(0.10 + 0.90/100) ≈ **9×**; the whole loop `anneal_wheel`: estimate **50 to 100×** (392 → 4 to 8 s/program) | the bundle carries only `scripts/*.py`: the C source as a string in `.py`, compilation `cc -O3 -shared` on first run into a cache by sha256; gcc 14 is on aarch64, **verify on x86** | manual memory; a different float summation order (tolerance 1e-9) |
| (iii) Rust, PyO3 + maturin | the same | as (ii) | there is no `cargo`/`rustc` on the Pi; a wheel per arch (aarch64 + x86_64), installation via `uv sync` from a path/git dependency, outside `lamac_api.py deploy` | the most expensive build, the safest code |
| (iv) Numba | the same | ~as (ii), JIT ~s per process (`cache=True`) | deploy as today (pure `.py`), dependency via `uv sync`; numba is not in the venv | **numba holds an upper bound on numpy; the project wants `numpy>=2.5.3`: verify `uv add numba` (hypothesis: it does not work today)**; verify llvmlite aarch64 + py3.13 |

Compiling only the wheel (literally idea d) gives the sieve at most 1/(1 − 0.39) = 1.6×, as much as (0) for free; on hruba 0.2 % = nothing.

Tests: Python stays the oracle. Wheel: an exhaustive comparison of `move`/`emit` for all rings × items × 17 and 289 turns × 8 moves × 10 outputs (~250 thousand cases, seconds) and of the `Wheel.table` tables for a sample of 10,000 programs from `wheel_programs_list_v2.jsonl`. Scorer: random keys and sequences of changes, `total_bits` and the delta against `Scorer.set_keys` (1e-9). Annealing (a different RNG): the check must return 13 to 15 of 17 letters like Python; the final key recomputed by Python. Asm: programs translated from the `Program` family must give the same tables bit by bit.

## 4. Assembly

- One set over the tables from point 2 (~15 instructions from the TODO item "Wheel assembly"), a program ≤ 10 lines, an interpreter: ≤ 10 instructions per letter. Python over tables ~0.3 µs/instruction → `encipher` ~45 ms; C ~10 ns → ~1.5 ms.
- Evaluation = the forward measure of the sieve (36 measures, Python): after (0)+(i) ~1.2 s / text; a gate of kinds in C ~1 ms. **The ceiling is the measure, not the wheel.**
- Pool-day = 1,300 core-hours = 4.68 M core-s.

| evaluation | s / program | programs per pool-day |
|---|---|---|
| sieve today | 3.05 | 1.5 M (the whole family v1 + v2, 743 thousand, = 0.5 pool-day) |
| asm, Python measures after (0)+(i) | ~1.3 | ~3.6 M |
| asm, C gate + Python measures only on survivors | ~0.8 | ~6 M |
| asm, the whole evaluation in C (a subset of measures + trigram bits) | ~0.01 | ~470 M |
| hruba today / with annealing in C | 392 / 4 to 8 | 12 thousand / 0.6 to 1.2 M |

The space (assumption ~60 choices per line = 15 instructions × ~4 operands, before merging by table, which today gives 2 to 10×): 3 lines 2.2e5, 4 lines 1.3e7, 5 lines 7.8e8, 10 lines 6e17. With Python measures: exhaustive up to 3 lines in hours, 4 lines ~2 to 4 pool-days; 5 lines only with evaluation in C (~1.7 pool-days). Longer programs only annealing/mutation: a chain of 1e5 evaluations = ~36 chains per pool-day with Python measures, ~4,700 with C evaluation. Every search must first find a planted asm program (gate), until the sieve has a gate against the manuscript (TODO, fix 2), the verdict of asm over the forward measure says only "no program out of N".

## 5. Verdict

Worth it, but **not the wheel**: the wheel is 39 % of the sieve (a memo cuts it to ~1 % in Python) and 0.2 % of hruba. The hot spot is the trigram score of annealing (90 % of hruba, teorie, cores) and in the sieve the measure `lm_gain` (25 %).
Order: (1) memo `Wheel.run` + NumPy `lm_gain` (sieve 2.4×, no deploy); (2) annealing in C via `ctypes` (or Numba, if it passes with numpy 2.5), hruba 50 to 100×: 29,298 programs above null from 3,190 core-h to 30 to 65; (3) geometry tables + asm interpreter in Python, C only when the evaluation stops being Python.
Minimal PoC: `WheelScorer.try_positions` + the key/turn moves of `anneal_wheel` in C, a differential test of `total_bits` against `lamac.Scorer`, check 13 to 15/17, measure moves/s on the program `k1 below proj_above` (`--shards 29298 --shard 7`, today ~140 moves/s CPU).
