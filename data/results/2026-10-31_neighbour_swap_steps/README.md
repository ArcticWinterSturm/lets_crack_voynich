# 2026-10-31 neighbour_swap_steps

```toml
jmeno = "neighbour_swap_steps"
datum = 2026-10-31
rodina = ""
co = "Swaps between similar neighbours in a line as steps along the row of the wheel (RemoteFox 31 Oct: \"after a word with t a word with k\")"
otazka = "Are pairs of similar neighbouring words the same piece of plaintext under a wheel that turned between the words? Then the swaps of units between them sit on fixed steps along the row of seventeen (t ↔ k = step 4); otherwise (Timm & Schinner) it is a copy of the neighbouring word with a variation unrelated to the row."
mira = "Neighbours within a line (without the first and last word, within one part of the line), similar = Levenshtein on wheel-alphabet units ≤ 1 for words of 3–4 units, ≤ 2 from 5, all readings per occurrence; swap x → y = shift place(y) − place(x) mod 17 (r = 4, f/p = 9, q s i n and the a family off the row). Decided by the coherence κ = share of the most frequent shift on the row of f57v minus its mean over 200 shuffled rows, z of κ against the null (a). Alongside: distribution of shifts, H, excess after the shift, share of pairs with 2+ swaps with the same shift, t → k."
nula = "(a) similar ordered pairs of the same page that are not neighbours, both words inside the line, seam of the second word held (the word before it ends with the same unit as the first), drawn per page in the number of neighbouring pairs of that page, 200 draws; (b) box.control.seam_shuffle (seam and page held), 40 draws; alongside the controller's swap of inner words within a line."
kontrola = "Plant on manuscript words shuffled by seam_shuffle per page, in 1.2 % of inner neighbouring places the second word is the first word again with 1 swap (from 5 units half with 2) and scribe errors 4 % per unit. POS: swaps of +4 along the row, the most frequent shift 4 must come out and z of κ ≥ 2; NEG: swap for a unit drawn from the text frequencies (Timm), z of κ < 2. Prediction written in the printout before the measurement."
skript = "scripts/analysis/slovo/neighbour_swap_steps.py"
skripty = ["scripts/analysis/slovo/neighbour_swap_steps.py"]
commit = "3083e78f"
verdikt = "ne"
vysledek = "ne: swaps between similar neighbours do not sit on a fixed step along the row of the wheel. The coherence along the row is LOWER for neighbours than for non-neighbouring similar pairs of the same page (κ 0.028 against 0.046, z −2.12, in the salts −1.41 to −2.05; rs_hook −2.03, bench=unit −2.61, ZL −2.17), t → k 71 against 88.6 in the null (a); the check passed with margin (POS z of κ +11.4, quarter strength +4.9; NEG −1.93). There are more similar neighbours than after shuffling the page (1,899 against 1,609, z +10.1), but only a little more than after shuffling within a line (1,849, z +1.7): similarity is a matter of the line, not of neighbourhood."
fakta = []
soubory = ["neighbour_swap_steps_run.txt", "neighbour_swap_steps_rs_hook_run.txt", "neighbour_swap_steps_bench_unit_run.txt", "neighbour_swap_steps_zl_run.txt", "neighbour_swap_steps_salts.txt"]
data_v_gitu = true
vyplneno = "by hand (agent sousede, 31 Oct 2026 22:16)"
```

**Question.** RemoteFox 31 Oct (f58r.23–24, f85r1.8): "it seems to me that after a word with "t" a word with "k" often follows, like ala otar okar, chotar okeal, qokalchar otal, oteoos okeal, otalor cheoekar"; "when there is some word like ala otchedy then after it comes qokchdy, like instead of t there is simply k, the word in another shape, but strangely similar". The controller's interpretation, which he confirmed: are similar neighbours the same piece of plaintext under a wheel turned between the words? Then the swaps of units between them sit on fixed steps along the row (places 1–17, `o` = 1, `l d r k t` = 2, 3, 4, 7, 11, `t` ↔ `k` = step 4). Alternative Timm & Schinner: a copy of the neighbouring word with a variation unrelated to the row.

**Text source.** `box.sources.using("remotefox", "canon")`, paragraph text (207 pages, 35,052 words): his reading on f49v, f58r, f66r, elsewhere ZL through the canon, all readings per occurrence (the pair of readings with the smallest distance). Alongside `rs_hook`, `bench=unit` (bench as a unit, closest to EVA) and ZL everywhere.

**Measure.** Neighbouring pairs within a line (edge words out, words in one part of the line). Similar = Levenshtein on wheel-alphabet units ≤ 1 when the shorter word has 3–4 units, ≤ 2 from 5; distance 0 under some pair of readings = the same word. From the alignment, swaps x → y, shift = place(y) − place(x) mod 17. Places from `box.sources.wheel.row()`: `o` 1, `l` 2, `d` 3, `r` 4, `v` 5, `x` 6, `k` 7, `m` 8, `f`/`p` 9 (one place, canon point 5), `t` 11, `y` 15, `e` 16. **`r` also stands at place 12, in all four turns of the row read doubtfully (`r?`); it takes its certain place 4.** Swaps of `r` are a minority among the swaps on the row (`r → l` 28, `r → y` 7). `q s i n` and the `a` family are off the row (504 swaps out of 1,582), they have no shift. **Decided by the coherence κ:** a fixed step puts *different* pairs of letters on one shift, and only a real row can do that. One pair of letters that is swapped often (`t → k` of the dictionary, `x → e` of the scribe's variation) is concentrated on every row and κ subtracts it. κ = share of the most frequent shift on the row of f57v minus its mean over 200 rows with shuffled places, z of κ = neighbours against draws of the null (a).

**Null.** (a) similar ordered pairs of the same page that are not neighbours: both words inside the line, seam of the second word held (the word before it ends with the same unit as the first). It holds the page, the vocabulary, the similarity and the seam, it takes the order. Drawn per page in the number of neighbouring pairs of that page, 200 draws. (b) `box.control.seam_shuffle` (words with the same first and last unit swapped within a page: seam and page held), 40 draws; alongside the controller's null, inner words of the line shuffled (edges in place, seam not).

**Check** (prediction in the printout before the manuscript). The plant stands on manuscript words shuffled by `seam_shuffle` per page (neighbourhood gone, dictionary and seam remain). In 1.2 % of inner neighbouring places the second word is the first word again with one swap (from 5 units half with two), then scribe errors 4 % per unit (half a wrong unit, half a dropped one). 1.2 % ≈ the controller's rough excess (~230 pairs in the book), so the strength the phenomenon would have if it were entirely from the turns of the wheel.

| | prediction | result (registered draw) | salts 1–5 |
|---|---|---|---|
| POS (+4 along the row, 204 pairs) | most frequent shift 4, z ≥ 4 | shift 4 (share 0.289 against 0.167), z of κ +11.39 | +10.52 to +12.98 |
| POS quarter strength (46 pairs, printout only) | — | z of κ +4.91 | — |
| NEG (random swaps, 209 pairs) | z < 2 | z of κ −1.93 | −3.11 to −1.53 |
| manuscript | z < 2, "ne" | z of κ −2.12 | −2.05 to −1.41 |

**The check first failed and the tool changed (also recorded in the printout, "Changes after a look").** The first deciding number was "the largest excess of one shift over the null (a) against the largest in the draws of the null" (z of the step). The registered NEG draw passed (1.0 to 1.4), but in salts 1–5 it did not pass even once (z +2.15 to +8.37). Random swaps weighted by unit frequencies pile up on a few pairs of letters (`o → y`, `l → e`) and every change in *which* letters are swapped comes out as an excess of some shift. So the measure did not measure a fixed step. It was replaced by κ with a permuted row; similarity, nulls and plants stayed. The manuscript had been measured with the old measure by then (z of the step +2.61 at shift 11, not 4). The second prediction for κ is written before the κ run. The verdict rule (z of κ ≥ 4 platí, 2 to 4 slabé, < 2 ne = the 2σ margin of the battery) was also set only after a look.

**Result: ne.** Swaps between similar neighbours do not sit on a fixed step along the row of the wheel, in any reading:

| reading | similar neighbours | seam_shuffle | in the line | κ neighbours | κ null (a) | z of κ | t → k (null a) |
|---|---|---|---|---|---|---|---|
| canon | 1,899 | 1,609 (z +10.1) | 1,849 (z +1.7) | 0.028 | 0.046 | −2.12 | 71 (88.6) |
| rs_hook | 1,903 | 1,616 (z +10.1) | 1,854 (z +1.7) | 0.027 | 0.045 | −2.03 | 71 (88.8) |
| bench=unit | 1,255 | 1,025 (z +8.6) | 1,172 (z +3.3) | 0.045 | 0.079 | −2.61 | 58 (75.9) |
| ZL everywhere | 1,902 | 1,612 (z +10.5) | 1,853 (z +1.7) | 0.027 | 0.046 | −2.17 | 71 (88.8) |

- Neighbours are *less* coherent along the row than non-neighbouring similar pairs of the same page (z of κ −1.4 to −2.6). Entropy of the shifts 3.66 against 3.56 bits in the null (a), the most frequent shift 4 has 0.165 against 0.188. Pairs with two or more swaps on the row have all shifts equal in 0.055 (163 pairs) against 0.080 in the null (a), while POS gives 0.222.
- There are more similar neighbours than after shuffling the page (z +10), but only a little more than after shuffling within the line (z +1.7; in `bench=unit`, closest to EVA, z +3.3, as the controller's rough number). Word similarity is a matter of the line, not of neighbourhood. On the wheel this means that the setting is held rather by the line than by a step between words (hypothesis).
- `t → k` is 71 among neighbours, below the null (a) (88.6) and at the level of shuffling within the line (67.9). The opposite direction `k → t` is 84 against 59.4 (post hoc, untested). That fits I96 (`k` before `t` in a line), not "after t comes k".
- RemoteFox's examples from f58r (`eeot[ar] oke[al]`, `oteeos oke[al]`, `qok[al]ee[ar] ot[al]`, `ot[al]or eeeoek[ar]`) differ by 3 or more units in the wheel alphabet, so by the measure they are not similar neighbours. It is his first observation, "a word with t, after it a word with k", which the controller roughly measured below the null (z −2.1). In f85r1.8, `qoteedy` and `qokeedy` stand every other word (`qoteedy opeesd qokeedy`), not side by side.

**Most frequent swaps between similar neighbours** (wheel alphabet: `ee` = `ch`, bench with the sign `tee` / `kee` / `see`, the `a` family in square brackets as one sign; places on the row; neighbours against the null (a)):

| swap | places | shift | neighbours | null (a) | manuscript words |
|---|---|---|---|---|---|
| `k → t` | 7 → 11 | 4 | 84 | 59.4 | `okeeoy oteeol` (f1r.8), `keeoy teeey` (f5r.2), `eekeey seeteey` (f11v.2) |
| `e → k` | 16 → 7 | 8 | 82 | 100.6 | `eeey keey` (f1r.26), `eeol keol` (f2v.6), `eey key` (f4v.14) |
| `t → k` | 11 → 7 | 13 | 71 | 88.6 | `dyteey ykeey` (f14v.3), `eetol eekor` (f17v.13) |
| `o → e` | 1 → 16 | 15 | 65 | 57.7 | `seeol seees` (f3v.3), `deeol deees` (f7v.4) |
| `k → e` | 7 → 16 | 9 | 59 | 66.3 | `kesey eesey` (f8r.20), `okeol teeol` (f17v.16) |
| `e → o` | 16 → 1 | 2 | 58 | 72.5 | `oteey oteos` (f1r.4), `eeeor qoeor` (f3r.19) |
| `e → d` | 16 → 3 | 4 | 56 | 83.1 | `teeey teeody` (f21r.9), `eeey deey` (f31r.11) |
| `d → e` | 3 → 16 | 13 | 48 | 103.7 | `dykeey eekeey` (f7v.3), `ytedy eteey` (f41r.4) |
| `o → l` | 1 → 2 | 1 | 33 | 25.2 | `qokeedy olkeedy` (f75r.39), `qokedy lkedy` (f76r.5) |

Shifts above the null (a) (|z| ≥ 2) are scattered over different pairs of letters, they do not pile up on one step: shift 1 (`o → l` 33 against 25.2), shift 11 (`k → o` 13 against 7.7, `r → y` 7 against 3.5); below the null shift 13 (`d → e`, `t → k`) and 5 (`t → e` 28 against 47.3). His pages: f58r 11 similar neighbouring pairs (shifts 7, 14, 11, each once), f66r 20, f49v 2. On a single page this is below the resolution limit.

**Limits.**
- The measure sees only pairs that differ by 1–2 units. A turn that shifts *every* unit on the row does not produce a similar word and this test is blind to it. The plant assumes that the wheel moves 1–2 units between the words (added by the agent, axis).
- One fixed step for the whole book. A step that changes by page or by pair is caught only by the share of equal shifts within a pair (0.055 against 0.080, ne), on 163 pairs. A step per page was not measured separately.
- The similarity (1 / 2 edits by length), the certain place of `r` = 4, `f`/`p` one place, one optimal alignment (diagonal from the end) and the pair of readings with the smallest distance are choices of the agent (axes). The `a` family, `s`, `q`, `i`, `n` are off the row and their swaps (504) have no shift.
- The plant stands on manuscript words (realistic vocabulary and seam), not on plaintext under the wheel. Its strength is the controller's rough excess; the resolution of the measure is around 50 pairs in the book (quarter strength from +4.9).
- The deciding number and the verdict rule were set only after a look at the manuscript (section Check); the old measure would have given "slabé" at shift 11, not at 4.
- Only neighbours directly side by side. Pairs every other word (`qoteedy … qokeedy`, f85r1.8) are in the null (a), not in the measure.
- Related to I213 (`neighbour_wheel_steps`, 26 Oct, check failed): there swaps as adjacent and opposite items of the wheel against a shuffled wheel, here the shift along the row against a shuffled row and non-neighbours of the same page.

**Files:** [neighbour_swap_steps_run.txt](neighbour_swap_steps_run.txt) (canon, registered draw), [neighbour_swap_steps_rs_hook_run.txt](neighbour_swap_steps_rs_hook_run.txt), [neighbour_swap_steps_bench_unit_run.txt](neighbour_swap_steps_bench_unit_run.txt), [neighbour_swap_steps_zl_run.txt](neighbour_swap_steps_zl_run.txt), [neighbour_swap_steps_salts.txt](neighbour_swap_steps_salts.txt) (salts 1–5, old and new measure). Locally 50 s and ~320 MB per run.
