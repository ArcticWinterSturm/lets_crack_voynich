# (e) Audit of the tests of crackers, sieves and solvers

A question from RemoteFox, 16 Oct 2026 ~05:00: do we have enough tests that the crackers, sieves and solvers really work and return something?
State: 126 tests from the affected files green (cracker cores 64 in 14 s, sieve/programs/language 35 in 34 s, solvers 27 in 253 s; load 9.9 from the runners).
Classes: **A** runs, output non-empty · **B** a planted signal comes back · **C** the null holds · **D** manuscript → a documented verdict · **E** determinism / regression.

## Tool × test

| tool | tests (file: count) | A | B | C | D | E |
|---|---|---|---|---|---|---|
| `lamac.py` | `test_lamac.py`: 23 | ✔ small annealing | ½ the planted key gives the inversion (`planted_share` = 1.0), annealing does not search for it | ½ the null `class`/`classpart` preserves groups | ✖ | ✔ checkpoint → the same bits and key; increment = recomputation |
| `lamac_kolo.py` (`WheelJob`) | `test_lamac_kolo.py`: 16 | ✔ `bits < 6` | ½ the check is decodable with the planted setting (noise < 0.1), annealing does not search for it | ½ the shuffled wheel preserves signs | ✖ | ✔ checkpoint; increment = recomputation |
| `lamac_teorie.py` (+ `--phase` pieces) | `test_lamac_teorie.py`: 12 | ✔ | ½ the check is decodable (≥ 12 signs, noise < 0.5); `initial_turns` returns the turns up to a shift (90 lines, 3 states): a heuristic, not annealing | ½ `shuffled` changes the geometry, preserves pieces | ✖ | ✖ |
| `lamac_slozeny.py` | none | ✖ | ✖ | ✖ | ✖ | ✖ |
| `lamac_prstenec3.py` | none | ✖ | ✖ | ✖ | ✖ | ✖ |
| `lamac_jadro.py` | `test_lamac_jadro.py`: 5 | ✖ | ½ construction of the check (≥ 15 homophones, plain < 3.5 b) | ½ shuffling preserves frequencies | ✖ | ✖ |
| `lamac_jednotky.py` | `test_lamac_jednotky.py`: 5 | ✖ | ½ the check without prefixes and decodable | ½ shuffling preserves lengths and glyphs | ✖ | ✖ |
| `lamac_hruba.py` | `test_lamac_hruba_resplit.py`: 5 (fragments only), `test_wheel_programs.py`: 1 (the name of a task) | ✖ | ✖ | ½ null = a program on the shuffled wheel (`test_wheel_programs`) | ✖ | ✖ |
| `lamac_sito.py` (+ `--homophones`) | `test_lamac_sito.py`: 14 (+1 param.), `test_sito_lavice_check.py`: 5 | ✖ | ½ a known program passes the gate on 5 seeds (lowest ratio of kinds ≥ 0.25); `plant_verdict` only the format on made-up records | ✖ | ✖ | ✔ hash of the enciphered text (`713da538…`); homophone slots deterministic |
| `reverzni_solver.py` (ladder) | `test_reverzni_solver.py`: 12 (+ param.) | ✔ | ✔ annealing finds the planted table exactly (30 programs, 15 lines, 1500 moves, score = 15/15); planted lines hold the true turn (3 programs × 400 words); 3a/3b ≥ 95 % of lines | ✔ random strings of 8 glyphs: < 30/300 decompose; the null of words preserves line lengths | ✖ | ✖ |
| `lamac_solver.py` | `test_lamac_solver.py`: 6 | ✔ small run, checkpoint `finished` | ½ `plant_holds` = the planted table explains its own lines; that annealing finds it is not checked | ✖ | ✖ | ✔ task names |
| `kolo.py` | the file does not exist; wheel geometry in `lamac_kolo.py` (`TURNS`, `CLICK`), see above | | | | | |
| `metrics.py` (36 measures, `held_out`, ranges) | none (`test_lamac_metrics.py` tests `lamac_metrics.py` = core-hours of the runners, not the measures) | ✖ | ✖ | ✖ | ✖ | ✖ |
| `language_model.py` | `test_language_model.py`: 2 (+ indirectly 7 files) | ✔ | ✔ Latin: own < 3.5 b, shuffled > 4.0 b, share of words > 0.5 against < 0.1 | ✔ shuffling = the same IoC | ✖ | ✖ |
| `null_readings.py`, `order_beyond_seam.py` | none | ✖ | ✖ | ✖ | ✖ | ✖ |

½ = the check is built and decodable with the planted key (construction, inversion), but the tool itself does not search for it in the test.

## Gaps

- **No test runs a cracker on a check and demands the key back.** The result "the check returns 13 to 15 of 17 letters" (skill, commits 71548582, 7abc7bee) exists only from queue runs, not as a test. The bug from 15 Oct (the quota of dropping from all items, a missing swap) would have passed the tests.
- **No test demands that annealing improve the start.** `test_tiny_anneal_keeps_the_constraints_and_checkpoints` and `test_tiny_wheel_anneal_runs_and_checkpoints` demand `bits < 6`; the start from a random key is 5.3 to 5.4 b (`test_lamac_prehled.py` l. 26, 588) → even an annealing that does nothing passes.
- **A trivial assert:** `tests/archive/test_lamac.py:115` `assert d_drop * sc.n > 0 or True` is always true; the cost of a dropped sign is not tested.
- **Dead tests:** `tests/archive/test_wheel_programs.py` defines `test_tables_round_trip_through_the_file` and `test_queue_names_brute_jobs` twice (l. 66/94, 80/108), 8 of 10 definitions collected; the content is identical, nothing is lost, only noise.
- **Check thresholds in code ≠ in documents:**
  - `lamac.py:125` `ok = bs <= control_bits + 0.25 and gain >= 0.1`; the share of planted cells (`planted_share`) is only printed. The docstring of `lamac_prehled.py:18` promises "≥ 15 % of planted cells", `piece_verdict` (l. 651–658) without `units_right`/`turns_right` gives `key_ok = True`.
  - `lamac_slozeny.py:76` `ok` without the returned turns (prints them, does not require them).
  - `lamac_jadro.py:71` threshold `right >= 0.3` (not 60 %); `lamac_kolo.py:115`, `lamac_prstenec3.py:84`, `lamac_teorie.py:129`, `lamac_jednotky.py:69` 60 % + gain 0.1.
  - `lamac_hruba.py`: no check; the program only against a single null (gain = null − program), "the winners then get a whole run with a check" (l. 15).
  - The tests see the thresholds 0.1 / 15 % / 60 % only on made-up numbers (`test_verdict_in_words`, `test_lamac_prehled.py` l. 260–265); the strength of the planted signal in the tests (noise < 0.1 / < 0.35 / < 0.5) is not related to the thresholds.
- **Self-referential check of the sieve:** `--plant` takes as the book a text enciphered by the planted program and measures against its own thirds (`planted_reference`, `lamac_sito.py:176`); 27/36 against its own reference, against the manuscript's ranges 3 to 5/36 as a null (FAKTA I122, `sito_lavice_check.py`). The check thus proves that a program is similar to itself, not that the sieve recognizes the true program on a reference of the manuscript's shape.
  - The right check: a reference from text A (plain seed 1, key 1), the sieve runs on plain seed 2 with a different key and a different cut of turns; the planted program among ≥ 200 random ones must be 1st with a margin from the 2nd of ≥ 3 measures and above its null; negative: a reference from a shuffled text → no program above null.
  - The second check: a reference from the manuscript, a planted program "as if the manuscript": ranges from half A of the manuscript, not from the whole manuscript (held-out via `metrics.held_out`).
- **Nulls without a test:** `null_readings.py`, `order_beyond_seam.py`: nowhere is it required that the null hold the seam (table end → beginning, 0.26 b) or the known word structure; `metrics.py` has no test that the manuscript falls 36/36 into its own ranges and a shuffled one does not.
- **D is missing everywhere:** no golden-file run on the manuscript (verdict + numbers from FAKTA).

## 5 missing tests, by weight

| # | test | spec per line | cost |
|---|---|---|---|
| 1 | `test_wheel_control_gives_the_key_back` (`lamac_kolo` / `lamac_teorie`) | check `--sample 6 --lang ofr`, seed 5, full annealing (~20,000 moves), 1 null: `turns_right ≥ 0.6·states`, `letters_right ≥ 0.6·17`, gain ≥ 0.1, `bits ≤ floor + 0.25`; marker `slow` | ½ day, run 2 to 5 min |
| 2 | `test_sieve_finds_a_planted_program_on_unseen_text` | reference from cipher P (plain seed 1), sieve on plain seed 2 + a different key, P among 200 random programs → P 1st with a margin ≥ 3 measures and above null; negative: a reference from a shuffled text → nobody above null | 1 day, run ~5 min |
| 3 | `test_anneal_improves_over_its_start` (all `Job.anneal*`, core, units) | on the check `best ≤ start_bits − 0.5` and `best ≤ floor + 0.25`; replace `bits < 6`; at the same time fix `test_lamac.py:115` | 2 h |
| 4 | `test_lamac_control_returns_planted_cells` (+ `ok` in `lamac.py` with `planted_share ≥ 0.15`) | check `states64 ofr`, seed 5: `planted_share(planted, ks, enc) ≥ 0.15` and gain ≥ 0.1; the same for `lamac_slozeny` (turns ≥ 60 %) | ½ day |
| 5 | `test_brute_force_ranks_the_planted_program_first` (`lamac_hruba`) | cipher `k2 below proj_below` on ofr, a shard with this program + 20 random ones: the true program has the highest gain above null, ≥ 0.1 | ½ to 1 day, run ~10 min |

Next in order: `metrics.py` (manuscript 36/36 in its own ranges, shuffled < 10/36, `held_out` does not leak); `null_readings`/`order_beyond_seam` (the null holds the seam table ± 0.02 b); a golden run of `reverzni_solver` on the manuscript (decision 3a).

## Verdict: does the tool demonstrably return a planted signal?

| tool | yes/no | by what |
|---|---|---|
| `reverzni_solver.py` | **yes** | annealing finds the planted table 15/15 (small pool) |
| `language_model.py` | **yes** | Latin against shuffled (a detector, not a cracker) |
| `lamac_solver.py` | no | only that the planted table holds itself |
| `lamac.py`, `lamac_kolo.py`, `lamac_teorie.py`, `lamac_prstenec3.py`, `lamac_slozeny.py`, `lamac_jadro.py`, `lamac_jednotky.py` | **no** (tests) | the check is only built; the return of the key only from queue runs (13 to 15 of 17 for the wheel), not guarded by a test |
| `lamac_hruba.py` | **no** | has no check at all |
| `lamac_sito.py` | **no** | `--plant` self-referential, the test only of the gate and the hashes |
| `metrics.py`, `null_readings.py`, `order_beyond_seam.py` | **no** | without a test |
