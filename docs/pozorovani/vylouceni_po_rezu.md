# Four exclusions of ciphers after splitting fused words

*Observation, 5 Oct 2026. In the table "What is excluded as a cipher" in `SIFRA.md` four classes kept the note "not remeasured": all exclusions arose on the text as written, and fused words are a habit of writing spaces ([cast corpus](odlity_korpus.md), [corpora](../distributed/korpusy/korpusy.md)). Here those four are remeasured on the split text, with a careful and a free cut. Script `scripts/archive/analysis/recheck_exclusions.py`, printouts in `data/results/2026-10-04_recheck/`.*

## In brief

| class | verdict | in one sentence |
|---|---|---|
| reshuffling of words and columns (E7, E8, E15) | **holds** | words link next to each other even more than before (neighbours 283 to 332 thousandths of a bit instead of 138), below each other nothing (at most 0.008 bits against 0.068 and more for texts written by columns) |
| filler and verbose substitution (A10) | **holds** | almost certain signs are 9.6 % before the cut and after it; the cut adds only spaces, it does not change signs inside words |
| entries in abbreviation | **holds as weakly as before, but only among full words**; on the whole split text **the test has no power** | without the cut-off pieces the manuscript has 0.000 to 0.003 bits and the cipher a median of 0.040; with the pieces the measure stops measuring the order (the cipher with shuffled words gives after the cut a median of 0.065) |
| key by pages or sheets (H17) | **holds for a key that renames a set of endings or cores; "moved 0" no longer holds** | a planted turn of eight endings the test still sees (from above +90); but after the cut two to five similar endings (`al`, `am`, `ar`, `ol`, `or`, `aiin`) swap places between sides of preference, for the free cut above zero |

The split text was really read: the old readers of the transcription see in form B 27,786 words (careful) and 28,975 (free) instead of 23,188, for hands 1 / 2 / 3 11,915 / 12,783 / 14,265 and 12,423 / 13,238 / 14,907 instead of 10,481 / 10,806 / 11,703. Every printout carries that count in the first line. A run on the text as written gave for all old scripts the old numbers (for `group_keys.py` to the sign the same printout as `data/results/2026-10-03_group_keys/group_keys_run.txt`).

## 1. Reshuffling of words and columns

| measure | as written | careful | free | check |
|---|---|---|---|---|
| E8, form B: link of words next to each other / below each other (thousandths of a bit) | 178 / 20 | 372 / 40 | 435 / 39 | Latin in lines 207 / 4, Latin written by columns 8 / 166 |
| E15: word above → word below, shift 0, whole word, A / B (bits) | 0.002 / 0.003 | 0.001 / 0.008 | 0.001 / 0.006 | 517 texts by columns: 5 % 0.068, median 0.186; the same texts by lines: 95 % 0.019 |
| E15: all shifts −3 to 3, words and cores, from the start of the line | −0.009 to 0.008 | −0.015 to 0.012 | −0.006 to 0.008 | |
| E7, form B: link of words in a line at distance 1 / 2 / 3 / 4 | 138 / 23 / 10 / −1 | 283 / 38 / 3 / −3 | 332 / 41 / 12 / −4 | the same text with words shuffled in the line: 8 to 25 at all distances |
| E7, form A | 87 / 28 / −4 / 13 | 179 / 15 / −2 / −18 | 179 / 10 / −14 / −12 | shuffled in the line 12 to 31 |
| E7, form B without cut-off pieces | 141 / 22 / 12 / 4 | | | |

**What it says.** A reshuffled order of words in a line would flatten the curve (a shuffled manuscript 8 to 25 at all distances; Latin 13 / 0 / 13 / 24 instead of 205 / 37 / 17 / 9). After the cut the manuscript has a peak at neighbours twice as high. Half of that peak is made by the cut itself: from one word it makes a pair of neighbours that fit together. Without cut-off pieces the curve is the same as on the written text (141 / 22 / 12 against 138 / 23 / 10), so the order of full words was not changed by the cut. Below each other nothing is read: the link is at least eight times smaller than for the weakest five percent of texts written by columns.

**The power of the test.** The checks of E8 and E15 are on Latin and on 517 comparison texts; they do not read the manuscript, so they are the same as before (the scan of the texts ran again, once for all three forms). For E7 the check is new and runs on the split text itself (words shuffled in the line).

**What did not work and what the test does not see.**
- E7 has no script (first night, only `docs/archiv/log_08.md`). I measured it again with my own measure: information between the 200 most frequent words above words shuffled in a page, starts `qo-`, `o-`, `q-` before a gallows taken off. The old numbers 146 / 45 / 33 and the ratio 0.31 it does not give exactly (138 / 23 / 10, ratio 0.17): the original measure probably did not hold the page, so the topic of the page stayed in it at greater distances. Languages by the same measure: Latin 205 / 37, Czech 247 / 40, Italian 489 / 98.
- The vertical link in E8 rose after the cut from 20 to 40. The null there shuffles words across a page and does not hold the place of a word in a line; after the cut short pieces stand more often at certain places of a line. `grid_order.py`, which shuffles inside a line, sees no vertical link. I did not analyse it separately.
- If the text were written by columns so that the cell is a word as written, the cut shifts the cell (a word is added in a line at roughly every fifth place). That is covered by the old run on the written text and shifts −3 to 3.
- Reshuffling of letters inside a word these three tests do not measure; that stands on the fixed places of signs in a word (A1, A2).
- As before: the measure E15 shows about a fifth of the real link, only comparison by the same measure holds; the profile "from the end of the line" has no power.

## 2. Filler and verbose substitution

| measure | as written | careful | free | check |
|---|---|---|---|---|
| almost certain signs (under 0.5 bits from the previous sign), form B | 9.6 % | 9.6 % | 9.6 % | Latin 1.8 %, German 3.1 %, Italian 1.0 %, Spanish 2.6 %, Czech 0.0 % |
| the same by EVA letters | 8.7 % | 8.7 % | 8.7 % | |
| bits per sign (with a space) | 2.12 | 2.06 | 2.08 | Latin 3.29, Italian 3.14, Czech 3.52 |
| `slot_info.py`: a sign from the rest of the word, `i` / `n` / `q` (bits) | 0.03 / 0.20 / 0.30 | 0.03 / 0.21 / 0.28 | 0.07 / 0.24 / 0.30 | filler la/ma 0.00, content 0.70 |
| the same `l` / `r` | 1.62 / 1.91 | 1.07 / 1.79 | 1.09 / 1.80 | |
| the same, start of a word / average | 1.25 / 0.85 | 1.14 / 0.84 | 1.29 / 0.87 | Latin average 0.35 |
| `padding.py`: without `qo-` and `-ey` signs drop away; bits per sign before → after | 13 %; 1.95 → 2.08 | 13 %; 1.89 → 1.99 | 13 %; 1.91 → 1.98 | pure filler would give about 2.24 |

**What it says.** The note in `SIFRA.md` was right: the cut adds spaces and leaves signs inside words, so the share of almost certain signs did not move even by a tenth of a percent (`q`→`o` 98 %, `ii`→`n` 95 %, `sh`→`e` 71 %). To the level of a language there would have to be about 40 % of them; that estimate is from the first night and I take it over. Signs that carry information carry it still: only `l` fell from 1.62 to 1.07, because `l` as a separate word is guessed more easily.

**The power of the test.** The check la/ma is on Czech and does not read the manuscript; I take it over (it is in the printouts again, 0.00 and 0.70).

**What did not work and what the test does not see.**
- The number 8 % has no script. I measured it again: signs by `lines.GLYPHS` give 9.6 %, EVA letters 8.7 % (the old 8 % was probably this). Bits per sign came out for the manuscript and for languages to the hundredth the same as in `docs/archiv/log_08.md` (2.12; Latin 3.29; Italian 3.14), so the measure is the same.
- The measure watches filler by signs. A verbose substitution where the unit is a whole short piece (`ol`, `ar`) or a whole word it does not see; that is a matter of the rows "word for word" and "syllable per word".

## 3. Entries in abbreviation

The measure is the same as in the fifth review (`scripts/archive/analysis/core_gain.py` over `scripts/archive/keyword_cipher.py`): how much the core of a word says about the core of the next word. 63 texts (the first of each language group), common words written by eight marks. The cipher was written as before (the same tables, the same seeds) and then cut by the same function as the machines in `scripts/archive/analysis/unglued_machines.py`: pieces of the manuscript, words from its own output.

| what is compared | manuscript A / B / hands 1, 2, 3 | cipher, real order: least / median | cipher, words shuffled before writing: least / median | texts at most at the level of B |
|---|---|---|---|---|
| as written; cipher as it wrote | 0.000 / 0.003 / 0.000, 0.001, 0.001 | 0.009 / 0.047 | 0.000 / 0.000 | 0 of 63 |
| careful cut of both | 0.002 / 0.011 / 0.002, 0.005, 0.003 | 0.084 / 0.150 | 0.007 / 0.065 | 0 of 63 |
| free cut of both | 0.001 / 0.012 / 0.000, 0.006, 0.002 | 0.106 / 0.164 | 0.089 / 0.138 | 0 of 63 |
| careful cut, cut-off pieces left out | 0.001 / 0.003 / 0.000, 0.002, 0.001 | 0.005 / 0.040 | 0.000 / 0.000 | 0 of 63 |
| cipher written with the tables of the carefully split text (uncut) against the carefully split manuscript | 0.002 / 0.011 | 0.011 / 0.044 | 0.000 / 0.000 | 1 of 63 |
| the same, free cut | 0.001 / 0.012 | 0.009 / 0.046 | 0.000 / 0.000 | 2 of 63 |

A weaker form of the entries (200 most frequent words left out, 62 texts): as written least 0.004 and median 0.034; without cut-off pieces least 0.003 and median 0.023, three texts of 62 at most at the level of form B; the cipher with the tables of the split text has at the level of the split manuscript eight texts of 62.

**What it says.**
- **The literally specified route (a cipher cut the same way as the manuscript) tells the manuscript from the cipher, but not by the order of entries.** The manuscript has 0.011 to 0.012, the cipher at least 0.084. But a cipher that has no order (words shuffled before writing) gives after the cut a median of 0.065 and below the manuscript lies one text of 63. The cut makes of one word a pair of neighbouring cores that belong together, and the measure then measures this, not the order of entries. On the whole split text the test thus has no power. That the cipher is so far above the manuscript says only that its words fall apart differently by the cut (the mark form 17 % of words carefully and 64 % freely, the form with words left out 43 % and 60 %; the manuscript 18 % and 24 %).
- **Among full words the exclusion holds as before.** When cut-off pieces are left out, the manuscript has 0.000 to 0.003 (form B 0.003, the same as before the cut) and the cipher a median of 0.040, least 0.005; the shuffled cipher 0.000 to 0.002, so here the measure measures the order. The rise of the manuscript from 0.003 to 0.011 is made only by the cut-off pieces.
- **The manuscript no longer lies below all only in one comparison**, and that is the one that favours it least: a cipher written straight with the tables of the split text cuts off no pieces, so it lacks what raised the linkage of the manuscript. Even so one to two texts of 63 are below the manuscript or at its level.

The exclusion is thus as strong as before the cut ("failed weakly"): it holds for the mark form, for the form with words left out the manuscript is at the lower edge (three texts of 62).

**The power of the test.** The check (shuffled words) ran again on all forms; it is exactly what showed that on the split text with pieces the measure does not hold.

**What the test does not see.**
- The tables of the cipher are from the manuscript (from the written one, in the last two rows from the split one); that is the same circle as before.
- The cipher itself fuses nothing. Entries written by a scribe who would fuse short pieces by the same habit as the manuscript I did not build; the row "pieces left out" is the closest to it.
- The second old reason (the abbreviation writes words that are not in the manuscript) I did not remeasure.

## 4. Key by pages or sheets (H17)

`scripts/archive/analysis/group_keys.py` unchanged, all sections; hands 1 / 2 / 3. Endings are paired between two sets of lines by the cores with which they stand; "moved" is the number of endings paired with another than themselves.

| measure | as written | careful | free | without cut-off pieces | check |
|---|---|---|---|---|---|
| sides of preference inside a hand: endings moved | 0 / 0 / 0 | 2 / 5 / 2 | 2 / 5 / 3 | 0 / 0 / 3 | shuffled sets move 1 to 3 |
| the same, gain of pairing | 0.000 / 0.000 / 0.000 | 0.006 / 0.041 / 0.000 | 0.013 / 0.104 / 0.046 | 0.000 / 0.000 / 0.047 | planted turn of eight endings: gain 3.4 to 5.2 |
| the same, z against shuffled sets | −0.9 / −0.5 / −0.6 | −0.2 / +1.3 / −0.8 | +0.8 / **+4.7** / **+7.9** | −0.7 / −0.8 / +2.2 | planted: z +112 to +737 |
| sides of preference: cores moved | 0 / 0 / 0 | 0 / 0 / 2 | 0 / 0 / 4 (z +4.1) | 0 / 0 / 0 | planted z +68 to +1,406 |
| sheet against the rest, endings: comparisons, median z, above +3 | 20; −0.2; M3 and T3 | 22; −0.2; T3 (+6.9) | 23; −0.1; T3 (+4.4) | 20; −0.1; M3 and T1 | planted z at least +13 / +91 / +67 |
| hand 1 against 2 and 3, endings: moved, z | 6; +17.9 | 5; +12.8 | 5; +26.0 | 6; +11.4 | |
| sharpness of endings by sheets against dealing | +12.3 / +16.5 / +12.5 % | +11.8 / +15.1 / +12.2 % | +10.1 / +15.2 / +10.8 % | | |
| sharpness of endings by the first sign of the line | −0.1 / +0.8 / +1.0 % | −0.1 / +0.5 / +0.8 % | −0.3 / +0.8 / +0.7 % | | |

Only pages without drawings (sections S and T, hand 3): sides of preference, endings, z −0.0 → **+10.7** (careful) → **+8.5** (free); without pieces +3.9. `al` ↔ `am` are moved.

**What it says.**
- **A key that would rename a set of endings or cores is not in the split text.** A planted turn of eight endings by one step gives a gain of 3.4 to 5.2; the manuscript has at most 0.104, i.e. at most a thirtieth. Cores are not moved at all for hands 1 and 2, for hand 3 two to four (`cheo` ↔ `cho`, `ai` ↔ `kai`, `cheo` ↔ `keeo`). Sheet against the rest: median z around zero, only the known sheet T3 jumps out.
- **But "moved 0" does not hold after the cut.** Between sides of preference `al` ↔ `am` swap places (hand 1), `aiin` → `al` → `am` and `ol` ↔ `or` (hand 2), `al` ↔ `ar` (hand 3). For the careful cut it is within the limits of shuffled sets (z −0.8 to +1.3), for the free cut for hands 2 and 3 above them (z +4.7 and +7.9), on pages without drawings for hand 3 even for the careful one (+10.7).
- **It is the same kind of shift as the known `ain` ↔ `aiin` and `or` ↔ `ol`, not a turned disc.** Only endings swap whose profiles are almost the same (agreement 0.95 to 1.00 with themselves and with the other), and those are exactly the ones that the cut cuts off as separate words (`al`, `ar`, `am`, `ol`, `or`). Without cut-off pieces it disappears entirely for hands 1 and 2 and for hand 3 it stays weak (z +2.2; on pages without drawings +3.9). Probably pages differ in how often which piece stands alone; that is preference, not a change of meaning. Verified on 5 Oct ([Endings that change sides of preference](koncovky_strany_obliby.md)): it is preference, but not in how often a piece stands alone (`al` alone is on both sides equally frequent, 30.7 and 29.1 per thousand), but in longer words in `-al` (64.6 against 25.5). The numbers "above chance" above are against a null that deals single lines; against a text with planted preference hand 3 comes out at +0.4 to +1.2 deviations and hand 2 for the free cut at +3.2.
- The preference of the sheet (sharpness of endings by sheets) holds almost unchanged.

**The power of the test.** The planted check is part of the script and ran on every form of the text again; it sees the turn everywhere (the weakest case: one sheet against the rest, z +13 on the written text, +91 and +67 on the split one).

**What the test does not see.**
- As before: a key over whole words.
- Newly visible is a limit from the other side: a renaming of two or three endings with a similar profile the test does not tell from preference. The planted check turns eight endings at once; a check that would swap only `al` and `am` is missing.

## What was run and how

- `scripts/archive/analysis/recheck_exclusions.py` runs the old scripts `transposition.py`, `grid_order.py`, `slot_info.py`, `padding.py` and `group_keys.py` unchanged, with the transcription slipped in through `unglued.read_as_manuscript`, and stores their printouts in `data/results/2026-10-04_recheck/<script>_<form>.txt` (forms `written`, `careful`, `loose`, for keys also `rest`). Three new measures (E7, almost certain signs, entries) it writes into `line_order.txt`, `certain_glyphs.txt` and `keyword_cores.txt` (single texts in `keyword_cores.jsonl`).
- **Caches:** none of those five scripts nor the readers of the transcription that they use stores results (I went through them), so there was nothing to redirect. No watched file changed.
- `grid_order.py` has `Pool(4)`; the script slips it its own, which goes through the comparison texts once with two processes and gives the result to all three forms. `core_gain.py` has `Pool(3)` and reads the manuscript only as written, so I do not run its `main` and call its functions (`gain`, `cores`, `mixed`) with two processes.
- What did not work: E7 and the share of almost certain signs have no original script (see above); both are measured again and the difference against the old numbers is described.
