# Handover blind_v2, 2 Nov 2026 (night)

The state of the work of the blind_v2 agent. The brief is not rewritten: the sections "Requirements of 2 Nov 2026", "Representation of the wheel and the program", "What not to do" and "Order of building and deployment" in `docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md` hold. Here is only the state.

Worktree `/home/bystrousak/.cache/voynich_worktrees/blind_v2`, branch `blind_v2` (rebased onto main 3be46283, then only my commits). Nothing pushed, nothing enqueued.

## State further on (the second agent, 2 Nov morning)

Code: `scripts/bruteforcers/short_programs/` `steps.py` (+ the step `thread`, shifts via the disc), `reading.py` (flat model, world from the codebook, nulls), `straighten.py` (straightener + setting + reading alternately), `scoring.py` (job record, nulls `dealt` and `atoms`, `gain_order`), `plant.py`, `gate.py` (gate, printout `data/results/2026-11-02_short_programs/gate_run.txt`), `short_programs.py` (`list` / `run` / `jobs`), `short_programs_floor.py`; `scripts/short_programs_w1.json` = 1,388 programs (218 under the strict rule too).

What turned out and changes the design:
- **A flat model does not determine the setting.** Another setting is just another substitution piece → sign, the straightener absorbs it; only a common substitution across paragraphs decides. Hence the setting is chosen only by the straightener (Viterbi under `φ`, the setting as a free state).
- **Choosing by order breaks the solver's goal** (synthetic, 3 collisions: true key −4.05, found −3.82 bits per letter). The default reading is therefore `--ties language`, `order` stays a switch (question 7).
- The gain per letter against a null from atoms is not enough (a bad program +0.79). The main measure `gain_order` = bits of the path through the page against **the same pieces dealt among the read words**.
- A plant must have different turns (`table_distance`); three beaks on the same turn are one substitution and the gate would pass even with the step switched off.

- Null `words` (read words dealt whole): the gain over pieces on f58r is the internal order of words (`q1+below+sign` +548 over pieces, +2 over words). A candidate needs both.

The gate passed (`data/results/2026-11-02_short_programs/`). Job files `data/short_programs_w1_jobs.txt` (45 lines, one quadrant) and `data/short_programs_w1any_jobs.txt` (56, `any`, with no proven power). Nothing enqueued, nothing pushed. Remaining: a decision on enqueueing, deploy, a verifying `try`, the wave, the floor.

## Done and tested

| what | files | commit | tests | numbers |
|---|---|---|---|---|
| his `_` in braces as a switch of reading | `scripts/page_readings.py` (`load(..., unsure=)`, `UNSURE`), `scripts/box/sources/manuscript.py` (`pages/page(unsure=)`, a note of the source with `wildcard`) | 01b62b91, 34f4efb3 | `tests/test_page_readings.py::test_an_underscore_in_braces_on_his_page_defined_or_wildcard` (f58r.4, f58r.24, f85r1.12) | `defined` (default): f58r.4 `sholalaim`, f58r.24 `takain taelain taolain`, f85r1.12 `aim`; `wildcard`: every `_` in an alternative = `?`, nothing or `??` (0 to 2 units); in the ZL templates `_` stays one unread glyph |
| consequences of the change of the reading layer | `tests/box/wheel/test_envelope.py` (catalogue 4,300 → 4,286 variants), `scripts/f58r_blind_languages.json` rebuilt (fingerprint) | f61c7fb4 | `tests/box`, `test_lang_power.py`, `test_f58r_blind.py` green | |
| deciphering battery | `scripts/box/battery/` (`decrypt.py`, `models.py`, `README.md`, `data/languages17.json` 3.1 MB, `data/latin.json` 0.5 MB) | 2d9ee0e0 | `tests/box/battery/test_decrypt.py` (6) | planted Latin of 500 letters by substitution: the solver returns 1.00 of the letters (4 seeds), C from 9.9 to 34, d2 0.80 against 0.21, E 0.90 against 0.45; noise nothing; the battery README has a table of tests and times |
| wheel as an array by angle | `scripts/box/wheel/angle_rings.py`, `scripts/box/wheel/data/angle_rings.json` (81 kB, fingerprint 682686ea56d8) | 2c51b576 | `tests/box/wheel/test_angle_rings.py` (3) | 3,600 cells per ring; gap in cells 0.280 / 0.386 / 0.278 / 0.327 (rings 1 to 4); all items in the array; only gaps narrower than a cell can vanish (the narrowest: ring 4 0.05°, ring 2 items follow each other directly); the sign under the thread agrees with the exact geometry in 0.983 / 1.000 / 0.994 / 0.998 apart from the edges |
| scribe steps and composition of programs (WIP) | `scripts/bruteforcers/short_programs/steps.py` | 5678a03a | `tests/bruteforcers/test_short_programs.py` (3; the step "below" from the row against the table of layer 1 of the same beak: agreement > 0.99) | see below |

Battery, key findings:
- A substitution solver without the homophone channel term (log₂ P(place | letter) = −log₂ of the number of places per letter) merges all 17 places into `e t s r a` and scores higher than the true key (−3.14 against −3.41 bits per letter). With it it returns the true key.
- The language by a bare ratio picks a small sharp model (Piedmontese), by z against the nulls Latin; z of the language needs ~40 nulls (6 were not enough, Navarrese won). In the battery `LANGUAGE_NULLS = 40`.
- d3 (counts of repetitions) is 1.00 on the plant and on noise: it does not discriminate.
- black and ruff are not on this machine (`~/voynich_venv` does not have them), the new files did not go through them.

Programs (`steps.py`), numbers from the composition:
- Setting per paragraph: cut 0 (`1234`, as drawn) 1, cut 2 (`12|34`, beaks of rings 3 and 4: `v` r4:1, `v` r3:30, `vo` r3:20) 3 × 68 places of the row, cut 3 (`123|4`, `v` r4:1) 68; 273 in all.
- Input `q1` to `q4` or `any` (the scribe chooses the quadrant); steps `below above opposite next2 prev2 next4 prev4 find1 find3 find4 bench2` (bench2 only last); output `item`, `sign`, `run`. 18,315 programs of length 1 to 3.
- Composition 1.6 ms per program (all 18,315 in 30 s, peak 317 MB).
- After merging (the same codebook [setting, 17, choices]) by the gap rule:

| length | programs | rule `setting` (a setting where some letter falls into a gap does not hold) | rule `letter` (only that letter cannot be written under that setting; the setting holds at ≥ 12 letters) |
|---|---|---|---|
| 1 | 165 | 11 (no setting 108, identity 45, same table 1) | 56 (no setting 48, identity 60, same 1) |
| 2 | 1,650 | 53 (1,419 / 135 / 43) | 231 (885 / 260 / 274) |
| 3 | 16,500 | 103 (15,655 / 405 / 337) | 700 (12,233 / 1,180 / 2,387) |

Identity = the program writes the sign of the row itself (the letter in the open; `f`/`p` of the row as one).

## In progress

**Reading the codebook by the VM2 core** (a prototype only in the scratchpad, hence here): a world with one view of kind 1 (grid), `view_a` = number of settings, `view_b` = 17 × choices, `cell_col` = the codebook flattened [setting, letter, choice] (−1 = nothing), cores = the universe of pieces (94). Program:

```
reg T state 273        ; paragraph setting as a state
segment:  CHOOSE T, 273 ; Viterbi chooses it at the start of the section (paragraph)
letter:   CHOOSE c, NCH ; quadrant at the input any
          ADD q, c, letter, #NCH, 0
          READ ZERO, T, q
```

`asm.compile_program(p, budget=4096)`, `core.sections(m, lattice, text, "best")`, section = paragraph. Lattice: a template world with all cores of the universe, `lattices.build([lattices.chains_of(w, bench_units=True) ...], template, pieces="world")` (f58r: 41 lines, W 15 kB). Verified on `any+below+item` under the Latin lattice: the best values of the paragraphs (−4,594.26 / −3,198.43 / −4,896.53) and the chosen settings (7, 109, 8) agree bit by bit with the loop over `T` as a hole; 0.8 s per page against 1.09 s. One table per program, the turn as a free initial state.

**Not done** (in the order of the brief): the null (dealt atoms of the paragraph over the envelope chains; logic as `f58r_blind.paragraph.null_page`), a lattice with a flat model of letters (brief: no alphabet in the search), the glyph stream into the battery, ranking, the round trip (gate), plant, floor, job file, `try`, `rodiny.toml`, the prefix in `lamac_queue.py`, `scripts/INDEX.md`, the result README.

## Dropped and why

- A cracker over raw instructions (MOV ADD … by length): RemoteFox corrected that, the program is the steps of the scribe.
- A reading with 34 positions of the alphabet (start × direction) under a common model of 17 classes inside the search: the brief "What not to do"; the alphabet from the start stays only as a reference in test A of the battery.
- Composition through exact geometry (`cross_angles` at every step): replaced by the array by angle, per the brief (difference only at the edges up to 0.1°).
- The first solver (random moves, Metropolis): merging of signs; replaced by a coordinate-wise output (all 23 letters for one place at once) with perturbations and restarts plus the homophone channel.
- "Is in a bench" as a sign inside an item: the wheel has no item with a bench (no `c?h`), hence `bench2` = an exception of layer 4 (a hit into a gap → the sign of the row under the thread into the bench `[X]`, a word only at gallows).

## What to take from the code so far

- Yes: `vm2.core` (`sections`, `CHOOSE` in SEGMENT for the setting as a state, `forward` for the plant), `vm2.lattices` (`build(pieces="world")`, `chains_of(bench_units=True)`, `chain_of_units`), `box.battery`, `box.wheel.angle_rings`, `box.wheel.geometry_vm` (setting and the test against layer 1), `box.control.streams`, the idea of the null from `f58r_blind.paragraph.null_page`, z by languages over the family from `f58r_blind_floor.Table.report`.
- No: `f58r_blind.search` and `readings` (profile legacy, the old `Machine`, the alphabet from the start in the search), the switches of `vm2.program0` (another representation), `f58r_blind.languages` (the battery has its own models with a trigram; the f58r_blind package stays for the old scripts).

## Measured costs (one x86 core, f58r = 373 words)

| what | time |
|---|---|
| composition of a program (codebook 273 × 17 × choices) | 1.6 ms |
| reading the codebook, setting as a state, one page | 0.8 s (`any`, 4 choices, 273 states) |
| reading, loop over the setting as a hole | 1.09 s |
| earlier probe, world of layer 1, one reading | 3.5 ms (4 states), 30 ms (272 states); section 4.8 / 171 ms |
| battery A bigram / trigram (27 languages, 34 positions of the alphabet) | 1.3 / 2.2 ms |
| battery B solver (4 restarts × 20 perturbations) | 2.2 s; 2 × 8: 0.53 s, returns 0.09 to 0.85; 1 × 4: 0.15 s, 0.07 to 0.40 |
| d1 + d3 / d2 / E / F | 1.4 / 0.3 / 3 to 8 / 0.3 ms (F + 1.7 s once for loading the corpus, only locally) |

Estimate of the wave (not measured in full): ~1,000 programs (rule `letter`) × (text and null 2 × 0.8 s + A + solver on the text and one null 2 × 2.2 s) ≈ 6 s per program ≈ 1.7 core-hours. No speedups are needed.

## Undecided questions

1. **The gap rule.** Strictly ("a hit into a gap = the program is invalid", after the setting) 167 programs remain and even the gate's program drops out: a sign at 2 in quadrant 1 → the next quadrant → copy from 4 has no turn where all 17 letters fall on an item of ring 4 (median 12 of 17); with a choice of quadrant (`any`) 209 settings. The rule `letter` gives 987 programs. Which one holds, and how should the gate encipher the letters that fall into a gap?
2. "Copy from 4" from the row = two steps `below` (the thread through ring 3 continues across the gap too) or a separate step "thread straight to X"?
3. The thread after `below`/`above`/`opposite` keeps its line (does not shift to the centre of the item hit); `find`, `next`/`prev` shift it to the centre of the new sign. Right?
4. "Find a sign on X": the nearest occurrence to the thread (the agent's addition) or the scribe's choice among occurrences (homophones)?
5. Setting: 68 places per beak (17 signs × 4 quadrants) against his "beaks × 17 signs".
6. "When in a bench, take from 2" as a gap exception (see Dropped) – what did he mean?
7. Without an alphabet in the search the VM reads with a flat model of letters: where two signs of the row write the same piece, the order decides, and the straightener gets an arbitrary choice. Leave it, or return all readings / alternate the straightener and the reading?
8. The wildcard `?` from `wildcard` is not yet known to the lattice (a unit `?` fits nothing); the second wave needs it.
9. Ranking of programs: z over the family from the straightener's gain (C) as the main one, z of the language in 17 classes (A) as a reference?
