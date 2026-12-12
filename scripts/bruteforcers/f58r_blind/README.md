# Cracker `f58r_blind`: blind reading of the first paragraph of f58r on VM2

RemoteFox 1 Nov 2026: "then i'd pick one page, probably the one i did yesterday with lots of text. key change by paragraphs. and brute-force it so it won't know what it's called. basically a complete attempt at decoding, first the first paragraph, all possible algorithms, shifts whatever, langdetect + pool."

**This is how I understood it:** every program that VM2 can run today is run on f58r.1–15 under every wheel setting that holds for the whole paragraph (start of the alphabet on the row, beak, for `1|2|3|4` the shift of the second disc; for Program 0 the start and the turn from the table of layer 1), and the paragraph is read back into the 17 classes of the row under every period language from `data/period`. No guess at the plaintext. What decides is how much the language adds on the paragraph against the same work on a null.

The family in [rodiny.toml](../../../docs/distributed/rodiny/rodiny.toml) (`f58r_blind`), jobs `f58r_blind: run --wave 1 --part K --parts N --job f58r_blind_w1_NNNN`.

| file | what it does |
|---|---|
| `f58r_blind.py` | pool job (`run`), cost of the space (`cost`), job file (`jobs`); plants as the text of a job (`--text plant_latin`, `plant_enhg`, `plant_negative`, `--chunk N`) |
| `f58r_blind_floor.py` | verdict over the checkpoints: z by language across the family, plants, readings of the best ones next to the words of the paragraph, verification on f58r.16–25 |
| `space.py` | space of programs (`human`, `wave1`, `program0`), cost for a human, variants `reset` / `flow`, waves |
| `search.py` | search for one program: two stages, text and null, measure `lift` |
| `readings.py` | VM2 lattice over all readings of a word (minimal automaton), W for the legacy world and for layer 1 |
| `paragraph.py` | paragraph from `box.sources`, atoms, null |
| `plant.py` | plants in the shape of the paragraph |
| `languages.py` | 75 languages in 17 classes, a common model; bundle `scripts/f58r_blind_languages.json` |

## Text

His reading of f58r (`box.sources`, `remotefox/cteni/f58r.txt`, sha `470f1744f345`, `READ_BY_REMOTEFOX`), paragraph 1 = 15 lines, 135 words (a comma = an uncertain space splits the word as in `box.sources`), 26 words with several readings. Every word carries all readings (`word.readings()`): his alternatives (`{e[s|r|d]e}`, `{r|s}`, `{y|a}`, `{i|_}` …) and the canon (`sh` = bench with `s`/`r`/`d`/`y` in three orders, `ch` = `e e`; reading of the code up to T139). The pieces of the wheel go through the same conversion (`readback.WheelTable` for legacy, `box.sources.CANON.units` for the pieces of layer 1).

## Space

| family | what | programs | settings per program |
|---|---|---|---|
| `human` | live combinations of `wheel_vm.HUMAN_AXES` (`--human K` = the K-th combination of `human_space()`) | 61,812 | 17 × 68 (× 68 for `1\|2\|3\|4`) |
| `wave1` | wave 1 of geo_readback without the column of signs (f58r has none): members that differ only in the column rule are one program; key = the setting of the paragraph | 864 | 17 × 68 |
| `program0` | Program 0 from the VM2 assignment on the world of layer 1: output view (rings 1, 3, 4 × whole / before / after, separately / joined run) × side (thread / opposite) × cut (`12\|34`, `1\|2\|34`; turn 0 = cut 0) × direction of the alphabet | 144 | 17 × turn (1, 445, 497 or 896) |

Variants: `reset` = the cursor at the start of every line goes back to the beak of the paragraph (as in f66r); a line is a VM2 section, so the same readings also give the variant "beak per line" (the sum over the lines of the best B of a line, only under the common model). `flow` = the cursor keeps running across lines (block LINE moved into PAGE), only for programs whose cursor moves.

**Cost for a human** (RemoteFox: "it won't be a completely crazy combination. We have to take into account that people used it"; "the cut is expensive, the sign cheap"): a point for every choice above the simplest: cut of a piece, an extra disc above two, step of the pointer, count mark, quadrant per letter, graph, counter-sign, place 16 as an operation, the unit `verbose` (the agent's, not his), for Program 0 the cut `1|2|34`, piece, joined run, side, opposite direction. The waves go from the cheapest. The cheapest live programs are rare: a live program must be able to write `q` (only `qokar` on ring 1), hence the output ring 1 or `i ring`.

## Search (search.py)

1. Every setting of the paragraph is read back under the **common model** (average of the conditional bigrams of the 75 languages), blind to the language. Score S = the best path of `core.decode` (the value at the last word of the section) + the page-reading constant: log2 P(letters | model) · P(units | machine) / P(units | book).
2. The two best keys (beak [and D2], for Program 0 the turn) under all 17 starts of the alphabet are read again under the common model and their letters (the words the program explains; a slip breaks the chain) are scored under every language: the log-likelihood ratio of language L against the common model, the best of 34 candidates.

**Measure = gain of the language over the null** (`search.lift`): that ratio on the paragraph minus on the null, the same program, variant and code. The bare gain (S of the paragraph minus S of the null under the common model) stays in the printout next to it; it is almost entirely the agreement of the words with the pieces of the wheel.

Why not the best path under every language (the first build, 1 and 2 Nov): (a) the bare gain over the null gave the neighbour of a negative plant +1,534 bits, although it reads nothing; (b) the maximum over the hidden letters of slips and over the freedom of reading rewards a sharp model on anything (folded Vietnamese won every null), and the null has more slips than the text the program reads, so the Latin of the true program of a Latin plant came out under its null (bare gain +2,665 bits, gain of the language −109); (c) the start of the alphabet only renames the letters, the common model hit the beak (34), the start did not (the true 14 was second). Hence the second stage over all starts and the language as a ratio of a fixed chain of letters. Printouts of the first build: `data/results/2026-11-02_f58r_blind/controls/first/`.

**Null:** the atoms of the paragraph (the place of a word with its alternatives; a word written in variants that cut it differently is one atom) dealt among the words, each word keeps its number of atoms. It keeps the units, their freedom of reading, the number and lengths of words and the lines. One draw per job, searched by the same code.

## Lattice over all readings (readings.py)

`vm2.legacy.lattice_of` reads one reading of a word (`Page.canonical`: every `sh` as `d e e`). Here a word is the minimal automaton of all its readings (`readback.minimal_automaton`), nodes in topological order, section = a path of 1 to `longest` units between two nodes; two sections may have the same `[a, b)` with different units. `vm2_decode` goes along the sections by `a`, so Viterbi picks the best reading without touching the core. The weights are as in `readback.Lattice` in mode `all`. On a page with one reading per word it is `legacy.lattice_of` bit for bit; over all readings = the maximum over the readings written out by hand (test).

## Limits

- Profile legacy (`ch` = `ee`, `sh` = bench), not the canon of 1 Nov (`sh`, `ch` as signs of the wheel; T139).
- The block WORD (length, last unit, marks) reads the canonical reading of the word; the path of a mark only where all readings end with its units.
- The unit `verbose` reads the best reading of the word (legacy), not a weighted sum.
- The variant "beak per line" only under the common model (the second stage would cost 68× more).
- Program 0 writes signs of the wheel, not units of the text: plants only from the family `human`.
- Plants run on a piece of the wave (programs with the same views around the true one), not on the whole wave.

## What would help in the core (for layers 3 and 4)

- A sum over paths (forward algorithm, a sum semiring instead of the maximum): the true likelihood P(paragraph | program, language) would compare languages without the bias of the maximum over the free letters of slips; today the driver gets around it with the ratio of a fixed chain of letters.
- Reading back under several languages in one pass (K bigrams at once), once the sum exists.
- A free initial state of a section (log weight per state instead of state 0): the beak of the paragraph would be absorbed by Viterbi instead of 68 calls.
- The lattice over all readings as an input of the core (a DAG with ending classes); today the driver assembles it over nodes and discards the paths of marks outside the single chain.
- `core.decode` allocates the working array and builds the plan at every call; at ~10^4 calls per program a repeated call over the same plan with different holes would help.
- `scripts/vm2/` on the pool (`BUNDLE_SUBDIRS` in `scripts/pool/lamac_bootstrap.py`).
