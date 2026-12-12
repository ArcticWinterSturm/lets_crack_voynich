# Study (c): f66r, one recipe, turn free per line

An idea of RemoteFox, 16 Oct 2026 ~05:00 (TODO, point c): brute force on f66r only; the rules (recipe, mirror, key, homophones) the same for the whole page, the starting turn of each line different, try all of them; one line nonsense = discard everything. A study only, nothing is run. Measurement on the Pi on the morning of 16 Oct, scripts outside the repo (`/tmp/f66r_study/`), listings copied here.

## 1. What is new and what already ran

| what | state |
|---|---|
| recipe fixed, turn free per line, key arbitrary | = rung 1 of `reverzni_solver.py`: the reading of a line = the turns under which each word decomposes into pieces of the recipe; the turn is searched per line already there |
| f66r | **was in no run**: f66r is hand 5 (`$H=5`), the solver, `lamac_hruba` and `lamac_teorie` take `--hand 23` |
| mirror "for all sentences" | is part of the recipe (`facing`), fixed with it |
| homophones, key | the gate is without a key (an arbitrary start item), so they do not change it; they decide only in the language judge |
| `lamac_teorie --state line` | a theory family (not programs): the turn free per line, the key annealed jointly; `pageline` = page shift + order of the line, not free |
| `lamac_hruba --state` | only `page` / `pageline`; it has no free turn per line |

## 2. The gate on f66r, measured (rung 1, list v1, cut 2/3, 17 turns)

f66r: 32 lines (f66r.50 to .81), 340 words, 166 distinct, 4 to 15 words per line, 41.7 glyphs per line. 111,859 recipes → 107,062 distinct by what they write (null of rings 105,936).

| text | bench | recipes with all 32 lines | ≥ 16 lines | ≥ 8 | max lines | most words by one recipe |
|---|---|---|---|---|---|---|
| f66r | glyph | **0** | 0 | 18 | 8 | 282 / 340 |
| shuffled words of f66r | glyph | 0 | 0 | 0 | 5 | 282 / 340 |
| shuffled rings | glyph | 0 | 0 | 14 | 8 | 278 / 340 |
| f66r | `ete` | **0** | 0 | 24 | 11 | 295 / 340 |
| shuffled words of f66r | `ete` | 0 | 0 | 18 | 8 | 295 / 340 |
| shuffled rings | `ete` | 0 | 0 | 18 | 11 | 294 / 340 |

- The best recipe everywhere is `k2 facing facing proj_below`; the same short lines survive it (indices 0, 6, 12, 14, 15, 18, 20, 28) on the wheel and on the shuffled rings.
- A word that no recipe of the list writes at any turn: 1 of 166 (`qokair`, 1 line). So the lines are not killed by an unwritable word, they are killed by **one recipe for all words**.
- Manuscript = null of rings (max 11 / 11, ≥ 8: 24 / 18). The same as rung 1 on hands 2+3 (12 to 17 % of lines, equal to both nulls).
- → "One line nonsense = everything gone" falls already at the gate, before any key: v1 × cut 2/3 does not let anything survive.

## 3. The language judge on a line (`Language.bits`, `medieval`)

A line of f66r gives 12.6 to 20.4 letters of plaintext (41.7 glyphs / average length of a piece 2.0 to 3.3 for five recipes). Windows of held-out text against the same shuffled (the same letters) and uniformly random letters, 200 draws:

| language | n | own (5–95 %) | shuffled | passes under 95 % of own | the best of 17 shuffled passes | uniform |
|---|---|---|---|---|---|---|
| ofr | 10 | 3.24 ± 0.33 (2.74 to 3.87) | 4.26 ± 0.46 | 20 % | 98 % | 5.19, 0 % |
| ofr | 15 | 3.14 ± 0.28 (2.72 to 3.62) | 4.31 ± 0.41 | 6 % | 46 % | 5.29, 0 % |
| ofr | 20 | 3.12 ± 0.25 (2.78 to 3.58) | 4.26 ± 0.30 | 0 % | 25 % | 5.32, 0 % |
| ofr | 30 | 3.09 ± 0.22 (2.76 to 3.41) | 4.33 ± 0.27 | 0 % | 0 % | 5.33, 0 % |
| latin | 15 | 3.37 ± 0.24 (2.98 to 3.78) | 4.42 ± 0.38 | 6 % | 53 % | 5.86, 0 % |
| latin | 20 | 3.32 ± 0.21 (3.01 to 3.72) | 4.39 ± 0.35 | 2 % | 22 % | 5.99, 0 % |

- The rule "kill at one bad line" kills the correct solution too: a threshold of 95 % per line → all 32 true lines pass with 0.95³² = **19 %**. For 95 % overall the threshold is 99.84 % per line (z ≈ 2.95): ofr n=20 3.86 bits, shuffled below it ~9 %, n=15 ~20 %.
- 17 free turns per line = 17 attempts; the best of 17 shuffled passes 25 to 98 %. And the key is annealed on the same lines (anything fits below unicity, study b: ~75 to 85 letters), so the line judge must stand against a null computed by the same annealing, not against a threshold.

## 4. Space and cost (one core of the Pi)

| step | size | cost |
|---|---|---|
| gate, list v1, cut 2/3, book + 2 nulls (bitsets, `RecipePool` + `explain`) | 107,062 recipes × 17³² combinations, pruned after each line | **309 to 409 s measured** (building the pool 130 to 203 s per wheel) |
| the same per recipe (`piece_masks` + `line_readings`) | | 0.54 s / recipe on 3 texts → 17 h of core; do not take |
| gate, v2 (631,256), cut 2/3 | 5.6 × v1 | ~30 to 40 min (estimate, linear) |
| gate, cuts 2/3+1/2, 2/3+3/4 | 289 turns per line | branches and bitsets ×17: v1 ~1.5 to 2 h per cut, v2 ~10 h per cut (estimate, not measured); in total v1 + v2 × 3 cuts ≈ 25 core-hours |
| key + homophones for survivors | a key of 23 letters into 31 to 68 items ≈ 92 to 108 bits: enumeration no, only annealing | `lamac_hruba` 65 to 290 s / program on 248 lines; f66r (32 lines) estimate 10 to 40 s / recipe / annealing; with 0 survivors 0 |

## 5. Null

- shuffled words of f66r across its lines (they keep the words and line lengths) and shuffled rings (`lamac_sito.shuffled_wheel`), both in the script above. On f66r the manuscript does not differ from them (table 2).
- For the language judge: the same recipe and annealing on shuffled rings; check = French enciphered by a recipe with a turn per line (`reverzni_solver.planted_lines`), all 32 lines must survive.

## 6. Verdict and minimal PoC

- **Done, negative:** a fixed recipe + a free turn per line does not let f66r survive with a single recipe of list v1 (glyph and `ete`), at most 11 of 32 lines, and the null of rings gives as many. The language judge has nothing to run on.
- Open: v2 (`first2/3`, `last2/3`, `or`; ~35 min) and two cuts (289 turns, ~25 core-hours); RemoteFox's transcription from paper (`remotefox_f66r_alt_prepis.md`) instead of ZL not measured (`qokair` is the only unwritable word, differences of reading will hardly lift the result 0 / 32 to 32).
- PoC = ~45 lines: f66r lines from `corpus.tokens()` (`page == "f66r"`, `kind P`, solver layers) + `reverzni_solver.RecipePool` / `explain` / `by_recipe`, the number of lines with ≥ 1 turn per recipe, the book and both nulls. Into the repo as a switch `reverzni_solver.py --ladder --rungs 1 --page f66r` (missing today, `manuscript_lines` takes hands 2+3) and `--list v2`; two cuts need `RecipePool(turns_of(cut))` instead of the fixed `"23"`.
