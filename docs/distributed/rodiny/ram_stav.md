# The frame is state, the core is content

## Idea

Ring 3 writes `okeeod` → `lkeeol` → `dkedar` (ring 1 above it `rkedam`): one core (`k` and a run of `e`), the front frames `o l d r` are places 1 to 4 of the row of seventeen in order, the back frames `od ol dar dam`. The scribe writes a unit of the plaintext as the core (fixed key) and the frame according to where the wheel stands; the place moves along the line (I95) and starts again on a new line. To decipher = to read the cores with a key, the frame is only state.

## How

- The manuscript in the wheel alphabet by the canon (`canon_alphabet.unit_readings`): `ee` two `e`, a sign in the bench `e` + sign + `e` in any order, bench with `s`, `r` or `d` nine readings, family `a` one unit, bare `c` before a gallows a begun bench, `k`/`t` and `p`/`f` separately, `q` is left. A word of one spelling takes the reading of the core that unambiguous words of the book write most often.
- **Core** = the stretch from the first to the last gallows or bench with a sign, with a run of `e` beside it; before it the front frame, after it the back one. A word without a gallows and bench: the core is the first run of `e`, otherwise an empty core.
- Hands 2 and 3: 2,277 lines, 22,064 words, 441 types of core, empty core 24.7 %.
- **Cracker:** the sequence of cores of all words in order, whole lines, under the trigrams of the language (`lamac.Scorer`). `cap1`: core → 0 or 1 letter, a letter on at most one core; `cap2`: a letter on at most two cores; `unit`: 1 to 3 letters per core; `frame`: a key separately for every class of the front frame.
- **Null:** cores shuffled only among words of the same hand with the same front frame and the same place in the line (places from 8 as one). It holds frames, seam, place in the line, pages, empty cores and the count of every type of core. 4 draws, 400,000 moves.
- **Score:** gain = bits per core of the null − bits per core of the text (as in s3b). Prediction "holds": gain at least 3× the range of the draws of the null and above +0.05.
- 9 languages: Latin, Castilian, Early New High German, Middle French, medieval Italian, Middle English, Middle High German, Occitan, Old Czech.

## Check

The real lines and frames of the sample, the cores replaced by a text of the language held aside: one letter per word with the core by a fixed key letter → core, share F of words as filler (core from the manuscript without a letter), 4 % of cores wrong, 2 % of letters omitted. In addition the manuscript with the cores shuffled once as in the null (gain should be ~0).

- **`cap1` passed.** Latin: F 0.3 +0.220, 14 of the 16 most frequent letters back; F 0.5 +0.085 (range 0.014), 13 of 16; shuffled cores +0.003. The other 8 languages: F 0.3 passed in 8 of 8 (+0.095 to +0.313), F 0.5 in 5 of 8, shuffled cores nothing in 8 of 8.
- **`cap2` and `unit` failed:** the score gives a key collapsed to the frequent letters 3.65 bits per core, the planted key 4.22.
- **`frame` failed:** F 0.5 +0.046, 3 of 16 letters; shuffled cores +0.019 at a range of 0.054.

## What came out

Manuscript, `cap1`: gain −0.019 to +0.011 at a range of the nulls 0.003 to 0.011, in all 9 languages within the range (Latin −0.006, Castilian −0.019, Middle French +0.008, medieval Italian +0.011). The stream read is mush (Latin `sssis esses sssui …`).

Verdict: **no** for `cap1` (core = one letter by a fixed key, frame only state); `cap2`, `unit` and `frame` without a verdict (check failed).

Variant `shift` (25 and 26 Oct, [I191](../../archiv/EXPERIMENTY_do_2026-10-29.md#ram-je-stav-jadro-cte-klic-otoceny-po-tride-ramu-i191)): one key core → cell, the cells ordered along the row, along ring 3 or in a grid sign × number of `e`, the key turned by a shift according to the class of the front frame. The check reads a planted text up to 60 % of filler words and a shuffled order of cells fails (1 of 16 letters); the manuscript in all 29 runs (hands 1 to 3, hands 2+3 in 9 languages, five pages, pages separately) in the null: **no up to 60 % filler**, above that the test is blind (the manuscript in the mode of I140 cannot be told from the null). A fixed key in the same skeleton reads a planted text up to 50 % filler; the condition "the planted key must pass" does not measure overfitting for a partial cipher.

## What follows for the machine

The core by itself, read by one key across the whole book, does not carry language, even when the frame is taken as state and the null holds frames, seam and place in the line. So the content either changes meaning with the state otherwise than by swapping a whole table, or is not in the core as a single letter.

## Limits

- The key is one for the whole book; homophones and a key by frame class without a passed check.
- The cut of the core is fixed (first to last gallows or bench); the core as a whole with the frame (several letters) only in the variant `unit`, which failed the check.
- F 0.5 passed only in 6 of 9 languages; a sparser cipher may fail.
- FAKTA I149.

## Files and codes

- Script: `scripts/archive/lamac_ramstav.py` (`--check`, `--variant cap1|cap2|unit|frame`).
- Dumps: Latin check `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_check/lamac_ramstav_check_run.txt`, checks of the other languages `data/lamac_ramstav_check_cap1_<jazyk>_<plant>_run.txt`, manuscript `data/lamac_ramstav_cap1_<jazyk>_run.txt`, summary of all 9 languages `data/results/2026-10-21_ramstav_check/ramstav_check_0627.txt`.
- An older test of the core in the reading before the canon: [word core](jadro.md) (I121).

State: **done** for `cap1` (21 Oct) and `shift` (26 Oct).
