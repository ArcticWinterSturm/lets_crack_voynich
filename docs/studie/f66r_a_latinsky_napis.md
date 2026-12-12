# Study: the inscription in Latin letters on f66r as the plaintext of the inscription above it

Idea (a) of RemoteFox, 16 Oct 2026 ~05:00 (`TODO.md`, "Three RemoteFox ideas on f66r"). Feasibility only; measurement on a sample, the script outside the repo.

## 1. What is what

| | text | locus / source | length |
|---|---|---|---|
| inscription in Latin letters | `u en mue clef` (provisionally); forum `den mus del` | scan only, in ZL it is not a locus; [chapter](../../remotefox/remotefox_analyza_kola.md#inscription-in-latin-letters-by-the-drawing-of-two-wheels-on-f66r-u-en-mue-clef) | 3 words under the arrow, 10 letters, 7 distinct (`e` 3×, `u` 2×) |
| reading of letters | 1. `jen aen alen uen clen aien dan len` (+ `-u`), 2. `mvo muo mus mua mue`, 3. `glep glef clef clep del` | table in the chapter | 15 × 4 × 5 = 300 readings (`v` = `u`, added `den`) |
| inscription above it | `otcheo,daiin.chty.ykees,cheg` (`g` = `m`) | `<f66r.82,@Lx>` in `data/ZL3b-n.txt`, "text above female figure" | 5 words, 20 glyphs (`GLYPHS`) |
| piece above the Latin letters | `otcheo daiin chty` (the left part above the circles, under `otcheo` an arrow) | ibid. | 3 words, 5 + 4 + 3 = 12 glyphs |

Three words in Latin letters under three words on the left: the word-to-word alignment is given by the drawing, not free.

## 2. What the theory itself says about it

- `remotefox_analyza_kola.md`, the chapter above: a hypothesis (12 Oct), "where the key changes in it"; only `m` and `mue clef` are certain; the sentence stands on three disputed letters; point 4 "what would decide" is exactly this test ("the only place of the book where the cipher and its reading stand together").
- [`remotefox_analyza_kola.md`, "Inscription in Latin letters at the drawing of two wheels on f66r"](../../remotefox/remotefox_analyza_kola.md#inscription-in-latin-letters-by-the-drawing-of-two-wheels-on-f66r-u-en-mue-clef): the same, state "hypothesis"; `remotefox_analyza_spojeni_dokumentu.md`, the experiment on the drawing below: the wheel as two wheels in two bands, the drawn position is not special.
- `remotefox_teorie.md`, "Latin letters on the row": Latin letters 17 places (`a b c d e f g i l m n o p r s t v`), a word carries 2 to 3 letters. Here 10 letters in 3 words = 3.3 letters per word, 1.2 glyphs per letter.

## 3. The space

| component | range | source |
|---|---|---|
| program (start, path, output, second path, `cat`/`or`) | 631,256 (list v2) | `wheel_programs.py`, `data/wheel_programs_list_v2.jsonl` |
| turns per line | 17 (cut 2/3); 289 (2/3 + 1/2 or 2/3 + 3/4) | `lamac_kolo.TURNS`, `lamac_sito.CUTS` |
| "configuration of signs" = key letter → item of the start ring | 7 letters into 31 to 68 items: 68⁷ ≈ 6.7·10¹² per configuration | rings of 51 / 68 / 31 / 35 items |
| homophones | letter → up to H items of the same text (`--homophones`, `choose cycle/prev/pos`) | `lamac_sito.homophone_slots` |
| reading of the inscription | 300 | table 1 |

Forward brute force (all keys, encipher, compare): 6.7·10¹² × 10.7·10⁶ configurations, infeasible. But the key need not be guessed: an inversion (like `reverzni_solver.py`) chops each of the three words into pieces that the program writes at the given turn, and the key is a constraint problem (injective letter → item, a repeated letter = the same piece). The key thereby vanishes from the space; what remains is program × turn × reading.

## 4. Test and cost (measured 16 Oct, Pi under load, script `/tmp/f66r_csp.py`)

- **Match:** exact, word = glued pieces of its letters, one turn for the whole inscription. Strictly: every letter writes a piece. Loosely: a letter may be silent (like `lamac_sito.encipher`, a piece `None` is dropped).
- **Analytically, strictly, without a run:** `mue` ends in `e`, so the piece `e` is the end of `daiin` (`n`, `iin`, `aiin`, …), and that must stand also in `otcheo` and `chty`. It does not. **`uen mue clef` → `otcheo daiin chty` is impossible in the model "letter = one item" for every program, turn and key.** The same for `u` (the beginning of `otcheo`, inside `daiin`). Loosely it works only with `e` and `u` both silent.
- A sample of 316 programs (every 2000th of v2) × 17 turns = 5,372 configurations × 300 readings = 1,611,600 pairs, strictly: **manuscript 0, null of rings 0**. 123 µs per pair.
- A sample of 32 programs, 544 configurations, loosely: manuscript 2 configurations / 32 pairs (16 readings, all `aien mu{o,s} …`, `uen mue clef` 0), **null of rings 4 / 99**, 5 random triples of words from the text 0. The loose mode equals the null: it has no teeth.
- Building the tables of pieces: 100 ms per program (17 turns, all items) → 17.5 core-hours for v2 and cut 2/3; or read the finished `wheel_programs_tables.jsonl` (676 MB, outside the tree).
- The whole space, cut 2/3, strictly, 300 readings: 10.7·10⁶ configurations; with the prefilter "each of the three words can be chopped" (one chopping per configuration, readings only on survivors) about 5 to 10 core-hours + tables. Cuts at two places: × 17 (289 turns), about 100 to 300 core-hours per variant.
- Homophones H = 2: `e` may have two items, the analytical prohibition falls; the space of keys grows, the CSP stays equally cheap (H items are tried instead of one).

## 5. Checks

- **Null of rings:** the same on `lamac_sito.shuffled_wheel` (at least 3 seeds); the verdict = the number of manuscript hits against the distribution of the null, not a bare hit.
- **Null of the target:** 100 random triples of neighboring words of paragraphs with the same lengths in glyphs (5, 4, 3); and the inscription `otcheo daiin chty` against random three-word groups of Latin letters (an Old French text from `data/period`) with the same pattern of letter repetition (`e` 3×, `u` 2×).
- **Check by planting:** a three-word sentence enciphered by `lamac_sito.encipher` with a known program and turn must come out with that program and turn (and with homophones H = 2 as well).
- Expected number of random hits: on the sample 0 in 1.6·10⁶ pairs of both sides, so below ~2·10⁻⁶ per pair; on the 3.2·10⁹ pairs of the whole space chance may give hundreds to thousands. Only the null from the same run says what a hit means.

## 6. Verdict

- **The strict model with `uen mue clef`: do not run, it is excluded by the pattern of letters** (point 4). It holds for all 631,256 programs and for cuts at two places; it does not hold for readings without `e` at the end of the second word (`muo`, `mus`, `mua`), nor with homophones.
- **The loose model (silent letters): do not run,** on the sample the null has more hits than the manuscript.
- **Worth a small PoC:** a strict inversion over the whole list v2, cut 2/3, 300 readings, H = 1 and H = 2, manuscript + 3 nulls of rings + null of the target + planting. The question: does some reading with some program come out only on the manuscript and not on the nulls?
- **PoC:** `scripts/f66r_napis_inverze.py`; inputs `data/wheel_programs_list_v2.jsonl` (or the tables), `data/ZL3b-n.txt` locus `f66r.82`, 300 readings from table 1; output `data/f66r_napis_inverze_run.txt` (hits per reading, per program, against the nulls). The cost about 25 core-hours = 8 to 9 h on three cores, or hourly fragments by programs (32 pieces).
- **Limits:** one inscription, 12 glyphs, 3 repeated letters: the test bears only "does not work" or "works even on the null"; a positive hit without clean nulls says nothing. The reading of the Latin letters is itself uncertain (the first word open).
