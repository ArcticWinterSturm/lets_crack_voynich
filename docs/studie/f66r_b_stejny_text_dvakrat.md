# Study: f66r, "the same text twice" (idea b)

A feasibility study, 16 Oct 2026 05:00. An idea of RemoteFox (`TODO.md`, f66r, point b): two lines of the same block are the same sentence enciphered twice, each time with a different sign of the column; (b1) one configuration for both, a language detector at the end; (b2) a French word list, a configuration under which a word of the list comes out of a Voynich word, the same configuration on the second version.

## 1. Two texts

- Block = a word of the left column + its lines ([transcription from paper](../../remotefox/remotefox_f66r_alt_prepis.md)): 15 blocks, 13 pairs + 2 triples (`qor` f66r.54–56, `ykaly` f66r.69–71) = 32 lines (ZL f66r.50–81), **19 pairs of lines**.
- Words per line 3 to 12 (average 9.2), 293 words, 4.61 glyphs per word (merged). **Only 3 pairs of 19 have the same number of words**; columns (word k against word k) 152.
- f66r is hand 5 (`$H=5`): it is not in the corpus of the reverse solver (hands 2 and 3).
- Already measured: [experiment 24](../../remotefox/remotefox_analyza_spojeni_dokumentu.md#experiment-24-two-lines-of-a-block-as-the-same-text-through-two-settings-of-two-wheels) (22,154 variations of seven crackers, a line of a block → the second line: nothing; in 158 columns not once the same word; the check passed).

## 2. The space of configurations and tests

- Configuration = a wheel program (`wheel_programs`, list v2: 631,256 tables) × move of line A × move of line B (cut 2/3: 17 × 17; cuts 2/3+1/2, 2/3+3/4: 289 × 289) × key letter → item (a plain one, ~20 letters into 35 to 51 items: log2 ≈ 92 to 108 bits).
- **The key drops out of the test:** "the same sentence" with a plain key = the same sequence of items. A pair of words passes only if there exists a sequence of items that under move A writes word A and under move B word B. Without a key and without a language; the language only over the survivors.
- b1: `Language("frm").bits` on the joined output; b2: membership in the word list.
- A French list of ~20 thousand words is not in the repo: the lexicon of `Language` (occurrence ≥ 2) `frm` 10,757, `ofr` 4,665 words.

## 3. Measurement on the Pi (16 Oct, one-off scripts outside the repo, the check with a planted text did not run)

| what | manuscript (19 pairs) | null (pairs of lines from different blocks) |
|---|---|---|
| column: both words decomposable into pieces (16 recipes of the sieve, cut 2/3, tA ≠ tB) | 5.41 % | 5.45 % |
| column: a common sequence of items (strict b) | 26 of 661,504 (0.004 %) | 15 of 670,208 (0.002 %) |
| configurations (recipe, tA, tB, pair) where at least half of the columns pass | 0 of 82,688 | 0 of 82,688 |

| b1, n letters | French median / 95th percentile | shuffled letters median | FP of a fixed configuration |
|---|---|---|---|
| 25 | 3.17 / 3.59 bit | 4.58 | 0 of 300 |
| 50 | 3.13 / 3.52 | 4.69 | 0 of 300 |
| 100 | 3.10 / 3.39 | 4.68 | 0 of 300 |

| b2 | length 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| a random string (letter frequencies of `frm`) is in the list | 30.2 % | 8.0 % | 1.4 % | 0.26 % |
| word 1: a key under which it is in the list exists (35 items) | 100 % | 100 % | 100 % | |
| word 2 hits the list, key partly given by word 1 (35 / 51 items, lengths 2+2, 3+3, 4+4) | 96.5 / 98.0 % | 87.3 / 90.5 % | 77.2 / 84.8 % | |

## 4. How many pairs are needed

- b1 with a fixed configuration: FP 0 already at 25 letters. But the key is being searched: unicity (key 92 to 108 bits + recipe ~20 + moves 8; French 4.7 − 3.1 = 1.6 bit of redundancy per letter) ≈ **75 to 85 letters of plaintext**. A pair of lines carries ~9 words × 2 to 3 letters ≈ 22 letters (both versions of the same text are one piece of information): **below unicity, anything fits**. The whole folio (16 texts ≈ 350 letters) is above it, only if the key holds for the whole page and only the move changes.
- b2, as written (both words in the list, not necessarily the same): a column carries −log2(0.77 to 0.98) = 0.03 to 0.38 bit. To outweigh the key (~92 bits) **245 to 3,000 columns; f66r has 152.** The searcher always finds false readings.
- Strict b (the same sentence): a column carries ~15 bits (0.004 %), a pair of lines with 9 columns ~135 bits: without a key a single pair decides; of 82,688 configurations none survived even to half a line, manuscript = null.

## 5. Cost and what it prunes

- Building the table of a program (17 moves): 37 ms; checking a column 61 µs.
- Strict b, the whole list v2, cut 2/3: tables 631,256 × 37 ms ≈ 6.5 h of core; pairs naively 631,256 × 272 × 19 × 61 µs ≈ 60 h, with a mask of moves per word (`reverzni_solver.word_turns`, passes 5.4 %) ≈ 3 h. **≈ 10 core-hours.** Cuts 2/3+1/2 and 2/3+3/4: table ×17, pairs of moves ×289 → hundreds of hours, only for programs surviving from cut 2/3.
- b2 with a key: branching per column of hundreds of words of the list, searching for the key = annealing (`substitution_climb`), not enumeration; per (program, tA, tB) minutes → 10⁸ configurations nonsensical. Pruning is possible only by strict b first.

## Verdict

- **b1 and b2 as written: do not do.** b2 is below unicity on f66r (152 columns against 245 to 3,000 needed), b1 on a pair of lines too; the searcher finds a reading for the manuscript and for the null alike.
- **Strict b (the same sequence of items, the key drops out) is cheap and sharp**, but the sample of 16 recipes gave manuscript = null and 16 pairs of 19 do not have the same number of words; experiment 24 is negative. Expectation: negative.
- **Minimal PoC, if it were done:** strict b over the whole list v2, cut 2/3, 19 pairs against pairs from different blocks, **with a check**: a French sentence enciphered twice (`lamac_sito.encipher`, the same key, two moves) must pass at its program and moves. Alignment of columns with word insertion (a word empty after dropped letters). ~10 core-hours, hourly fragments. The language (b1 over the whole folio, a shared key) only over the survivors.
- Out: the second version with a different ring (key by position, not by item), homophones, state from the text.
