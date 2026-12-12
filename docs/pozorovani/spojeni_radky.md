# What the sign before a line does to the words of the line: f66r and f49v (8 Oct 2026)

**Result: weak. The table "sign → what happens" does not come out from those two folios.** Of 147 measures twelve came out under 5 % (by chance there would be about 7.4) and one under 1 % (by chance about 1.5); the rarest result is 0.96 % and after multiplying by the number of measures nothing is left of it. The check says what that means: a rule that would change the ending of all words at a sign with four lines would be found by the procedure in 97 to 100 % of runs, a sign added before a quarter of the words in 100 %; a rule at a sign with one line it never finds. Theory 1 ("a sign from the wheel says what is not written in the lines next to the word") has a trace in the right direction (16 words against 27.7), but only at 3.7 %.

Theory 1 of the working page `remotefox_analyza_spojeni_dokumentu.md`. The script `scripts/archive/analysis/f66r_line_parts.py`, the printout `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt`; the first run with an error in one measure is `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run_first.txt`. The numbers are copied from the printout. A run takes 2 min 50 s when the machine does nothing else. No review.

## What is what

- **f66r:** 32 lines, each with one sign of the column (pairing by height from `f66r_figure.transcript`); two signs of the column have no line (`o` between the third and fourth paragraph, `t` at line 24) and dropped out. Signs with more lines: `y`, `o`, `d`, `f` four each, `x` three, `s` and `sh` two each; nine signs have one line (`169`, `air`, `c`, `172`, `195`, `l`, `r`, `t`, `p`).
- **f49v:** 26 lines, the column as `column_f49v.py` reads it (`f` = `p`, `@192` = `r`): `y` 5 lines, `e` 4, `p`, `o`, `r`, `140` three each, `k` two, `s`, `164`, `d` one each.
- **Block** (only f66r): the lines that own a word of the column; its item of the fourth ring according to I70.
- **Null:** signs redealt among the lines of the folio (5,000 times in the text as written, 1,000 times in the other forms); for blocks the items redealt among blocks. The lines stay whole.
- **Forms of the text:** all six (`metrics.STACKS`), f66r in addition in words of the transcription cut only at certain spaces (as the quick counts did).
- A rule of one sign can be searched only for a sign with at least two lines, i.e. for seven signs on each folio.

## Prediction and how it came out

Written in the docstring before the first run.

| prediction | how it came out |
|---|---|
| no whole table or substitution is rarer than 5 % after multiplying by the number of measures | came out (the smallest 7.5 %, substitutions from 11 %) |
| the quick count "ends with a ring item: 11 against 23" dissolves above 5 % when items are redealt among blocks | did not come out: 16 against 27.7, that much or fewer in 3.7 % of dealings (both ends 7.4 %); without the item `y` 12 against 17.4 (15.5 %) |
| words beginning with the sign of their line stay in surplus on f66r, f49v does not repeat it | partly: in its own line there is no surplus (15 against 16.1); there is in the line under the sign (25 against 15.6; 3.4 %) and f49v has the opposite there (0 against 3.5; 1.7 %) |
| common signs do not shift parts equally on both folios | nearly: core 0.96 % and start 2.7 %, both pulled by the sign `s`, which has one line on f49v |
| the book does not show candidates from the folios | came out (everything within 2.3 of spread, and the largest goes the opposite way from the folio) |
| check: full substitution at a sign with four lines is seen almost always, half about in half of the runs, at a sign with two lines rarely | the first two came out (97 to 100 %; 74 %); the third did not, full substitution at a sign with two lines is seen by f66r in 90 % of runs |

## What came out

### 1. Sign and parts of words: whole tables

In what percentage of dealings the table "sign × value of the part" comes out equally uneven or more uneven (as written; in parentheses the range over the other forms):

| part | f66r | f49v |
|---|---|---|
| start | 89.7 % (81.4 to 95.7) | 42.4 % (9.2 to 30.1) |
| core | 78.5 % (53.4 to 89.6) | 33.9 % (15.5 to 67.1) |
| ending | 88.3 % (72.6 to 97.6) | 30.0 % (10.5 to 31.1) |
| first glyph | 78.9 % (82.5 to 96.0) | 45.5 % (23.1 to 36.8) |
| last glyph | 88.6 % (64.9 to 99.8) | 7.9 % (7.4 to 26.6) |
| glyph anywhere in a word | 99.9 % (99.7 to 100.0) | 11.8 % (6.5 to 8.0) |
| first glyph of the line | 32.5 % (31.0 to 76.3) | 28.7 % (13.4 to 14.8) |
| last glyph of the line | 24.2 % (23.5 to 29.0) | 7.5 % (1.0 to 1.4) |

- **On f66r the sign says nothing about any part of words,** and the tables are even more even than chance (see point 7).
- **On f49v the last glyph of the line stands out** (1 % in five forms of six; see point 6).

### 2. The table "sign → what is missing and what is in surplus"

The rarest deficit and surplus of each sign (the count of words of its lines against the average of the dealings; in parentheses the share of dealings with that many or fewer, for a surplus with that many or more). Text as written; 462 cells on f66r and 294 on f49v.

| folio | sign | lines | missing | in surplus |
|---|---|---|---|---|
| f66r | `y` | 4 | ending `ol` 0 against 2.7 (6.7 %) | glyph `f` anywhere 5 against 1.0 (4.6 %) |
| f66r | `o` | 4 | ending `dy` 0 against 5.5 (0.40 %) | ending `ol` 6 against 2.8 (5.4 %) |
| f66r | `d` | 4 | glyph `s` anywhere 0 against 1.5 (16.7 %) | glyph `y` anywhere 25 against 21.4 (24.7 %) |
| f66r | `f` | 4 | ending `r` 0 against 1.9 (16.3 %) | ending `y` 11 against 6.2 (4.2 %) |
| f66r | `x` | 3 | core `k` 0 against 2.6 (9.3 %) | ending `edy` 7 against 3.4 (5.1 %) |
| f66r | `s` | 2 | first glyph `sh` 0 against 3.1 (3.5 %) | start `d` 9 against 2.7 (4.6 %) |
| f66r | `sh` | 2 | glyph `sh` anywhere 1 against 4.1 (4.7 %) | first glyph `a` 3 against 0.6 (2.9 %) |
| f49v | `y` | 5 | glyph `l` anywhere 2 against 5.8 (7.3 %) | without a core 10 against 4.7 (1.2 %) |
| f49v | `e` | 4 | last glyph `o` 1 against 3.2 (11.3 %) | core `ch` 8 against 2.8 (1.6 %) |
| f49v | `p` | 3 | last glyph `n` 0 against 3.1 (3.3 %) | glyph `sh` anywhere 4 against 1.9 (14.0 %) |
| f49v | `o` | 3 | first glyph `ch` 1 against 6.5 (2.0 %) | first glyph `sh` 4 against 1.2 (1.8 %) |
| f49v | `r` | 3 | glyph `a` anywhere 1 against 4.3 (6.7 %) | glyph `cth` anywhere 4 against 0.6 (0.14 %) |
| f49v | `140` | 3 | without a core 1 against 2.9 (20.6 %) | glyph `i` anywhere 3 against 0.6 (11.4 %) |
| f49v | `k` | 2 | without a core 0 against 1.9 (15.6 %) | first glyph `ch` 8 against 4.3 (10.4 %) |

- **The table exists, but it is not a rule.** Among hundreds of cells an equally outlying or more outlying cell somewhere in the table has 32.4 % of dealings on f66r (other forms 28.9 to 79.6 %) and 15.6 % on f49v (14.8 to 29.5 %).
- **The strongest cell of f66r:** at the sign `o` (lines 2, 7, 24, 29) there is not a single word with the ending `dy`, where 5.5 would be. On f49v nothing like that at `o` (there `ch` is missing at the start of a word).
- **The same sign does not do the same on both folios:** `y` has on f66r in addition `f` and `p` (two of its four lines open a paragraph), on f49v words without a core; `o` on f66r loses `dy`, on f49v `ch`.

### 3. Is one value replaced by another at a sign?

The largest substitution of the folio (the value that decreased most at a sign and the value that increased most; the size is the smaller of the two differences) and how often a dealing gives it equally large or larger:

| folio | part | at sign | decreased | increased | words | equal or more (range over forms) |
|---|---|---|---|---|---|---|
| f66r | start | `x` | `qo` | without a start | 3.0 | 89.6 % (59.6 to 94.9) |
| f66r | ending | `o` | `dy` | `ol` | 3.3 | 48.8 % (36.6 to 95.9) |
| f66r | first glyph | `s` | `sh` | `d` | 3.1 | 81.4 % (61.8 to 98.4) |
| f66r | last glyph | `o` | `y` | `l` | 2.5 | 86.7 % (64.3 to 84.0) |
| f49v | start | `o` | without a start | `qo` | 1.7 | 58.9 % (29.7 to 75.2) |
| f49v | ending | `y` | `ol` | without an ending | 2.6 | 31.0 % (20.8 to 63.7) |
| f49v | first glyph | `o` | `ch` | `sh` | 2.9 | 11.3 % (18.3 to 44.5) |
| f49v | last glyph | `e` | `o` | `l` | 2.2 | 50.0 % (27.9 to 72.3) |

- **No substitution is larger than chance gives.** The largest move two to three words.

### 4. The sign itself in the words of the line (recount of the quick counts)

| what is counted | f66r: observed / dealings (fewer; more) | f49v: observed / dealings (fewer; more) |
|---|---|---|
| words that begin with the sign, own line | 15 / 16.1 (48.1 %; 61.9 %) | 6 / 3.6 (95.6 %; 11.3 %) |
| the same, line above the sign | 18 / 15.8 (74.6 %; 32.5 %) | 4 / 3.2 (80.0 %; 41.8 %) |
| the same, line under the sign | 25 / 15.6 (97.9 %; 3.4 %) | 0 / 3.5 (1.7 %; 100.0 %) |
| words that end with the sign, own line | 18 / 25.2 (6.6 %; 96.0 %) | 11 / 11.7 (47.1 %; 66.1 %) |
| words that contain the sign | 65 / 71.6 (18.5 %; 85.1 %) | 27 / 30.5 (23.8 %; 83.3 %) |
| lines where the sign is not at all | 12 / 11.2 (82.0 %; 41.7 %) | 10 / 7.7 (95.0 %; 13.7 %) |
| lines whose first word begins with the sign | 2 / 2.2 | 1 / 0.9 |
| the sign before the first word of the line gives a word of the book | 4 of 32 / 5.2 (32.4 %; 87.1 %) | 2 of 26 / 2.9 (36.7 %; 87.9 %) |

- **The quick count "ends with the sign of its line 16 against 23" fits** (at certain spaces 16 against 23.5), but so few comes out in 5.5 to 6.6 % of dealings; on f49v nothing.
- **The quick count "begin with the sign 10 % against 5 %" was the line under the sign, not the line of the sign:** 25 against 15.6 (3.4 %). On f49v there is the opposite, no word against 3.5. Two folios, two directions.
- **The sign is not a letter written aside before the first word of the line:** a word of the book arises in 4 lines of 32 and 2 of 26, the same at a dealing of signs.

### 5. A word of the column and its item of the fourth ring (theory 1)

| what is counted | observed | at dealing | that much or fewer | rank among shifts of the column | range of "that much or fewer" over forms |
|---|---|---|---|---|---|
| words of the block that end with a ring item | 16 | 27.7 | 3.7 % | 1st of 15 | 2.7 to 7.0 % |
| the same without the item `y` | 12 | 17.4 | 15.5 % | 1st of 15 | 15.0 to 22.4 % |
| words that begin with the item | 6 | 8.9 | 27.4 % | 4th of 15 | 28.3 to 53.1 % |
| words that contain the item | 40 | 54.4 | 6.6 % | 2nd of 15 | 5.4 to 7.3 % |
| words with the same start as the word of the column | 40 | 50.6 | 13.3 % | 2nd of 15 | 3.8 to 16.6 % |
| words with the same ending | 28 | 34.2 | 12.6 % | 2nd of 15 | 11.9 to 30.8 % |
| words with the same last glyph | 72 | 86.6 | 4.3 % | 1st of 15 | 5.7 to 14.7 % |
| words with the same core | 10 | 7.6 | 81.5 % | 11th of 15 | |
| words with the same first glyph | 24 | 20.8 | 76.7 % | 11th of 15 | |
| words in a frame (begins with the item, ends with the sign of the line, or reversed) | 1 | 2.2 | 36.7 % | | |

- **The trace of theory 1 holds the direction:** words that end with the ring item of their block are 16 where a dealing of items gives 27.7 (at certain spaces 13 against 24.7; the quick count had 11 against 23). So few comes out in 3.7 % of dealings and of all fifteen shifts of the column of items the real position is the lowest.
- **Partly it stands on one item:** `y` lies on the block `saly` (lines 13 and 14, a short line and the first line of a paragraph), where 4 words of 18 end in `y`. Without `y` it is 12 against 17.4 (15.5 %).
- **Word ends and the word of the column go against each other more generally:** words of the block less often have the same last glyph (72 against 86.6), the same ending and the same start as the word of the column. These are measures that overlap (seven words of the column end in `y`), not four independent findings.
- **Check:** the rule "a word that ends with the item of its block is written without it" the measure sees in 31 % of runs when it holds in a quarter of the words, in 70 % at half, in 100 % at all; without a rule in 4 %. The deficit 16 against 27.7 corresponds to the rule in a quarter to a half of the words, or to chance of one in twenty-five.

By blocks (as written; in parentheses certain spaces):

| word of the column | item | words in the block | ends with the item | if another item lay here (average) |
|---|---|---|---|---|
| `rary` | `r` | 18 (18) | 2 (2) | 1.5 (1.5) |
| `sals` | `l` | 21 (18) | 2 (1) | 1.7 (1.5) |
| `qor` | `x` | 19 (19) | 0 (0) | 1.4 (1.4) |
| `dary` | `k` | 18 (18) | 0 (0) | 1.7 (1.7) |
| `ykeol` | `l` | 30 (24) | 3 (2) | 2.7 (2.2) |
| `saly` | `y` | 18 (16) | 4 (4) | 1.8 (1.7) |
| `salf` | `s` | 21 (19) | 0 (0) | 2.2 (1.9) |
| `fary` | `f` | 7 (4) | 0 (0) | 0.9 (0.3) |
| `qotesy` | `c` | 30 (27) | 0 (0) | 3.1 (2.8) |
| `ykaly` | `170` | 21 (21) | 0 (0) | 2.3 (2.3) |
| `doly` | `d` | 10 (8) | 1 (0) | 0.8 (0.5) |
| `saiin` | `aiin` | 31 (25) | 2 (2) | 2.7 (2.1) |
| `qokal` | `m` | 19 (19) | 0 (0) | 1.9 (1.9) |
| `qolsa` | `r` | 26 (25) | 2 (2) | 2.7 (2.6) |
| `raral` | `l` | 5 (5) | 0 (0) | 0.4 (0.4) |

Five items (`x`, `k`, `c`, `170`, `m`) cannot end a word and never contribute to the count; the count is carried by `r`, `l`, `y`, `s`, `f`, `d`, `aiin`.

### 6. f49v: the sign and the end of the line

It came out of the whole table "last glyph of the line" (7.5 % in the text as written; 1.0 to 1.4 % in the other five forms) and of the edges of the line against the neighbours:

| what is counted (f49v) | observed | at dealing | that much or fewer | that much or more |
|---|---|---|---|---|
| lines whose last word ends with the sign of the line | 0 | 2.2 | 5.5 % | 100.0 % |
| lines whose last word ends with the sign of the line under it | 5 | 2.2 | 99.5 % | 2.9 % |

- **The lines at `r` all three end in `y`** (`koddy`, `choky`, `chotchody`), **the lines at `y` never end in `y`** (five lines: `dam`, `chokag`, `qokg`, `s`, `daiin`), both lines at `k` end in `n`.
- **The line above the sign `y` ends in `y` in four cases of five.** In the row `p o r y e ɔ` the `y` stands right after `r`, so it is the same thing as the previous bullet plus one line.
- **What can be told from it:** the column is a fixed row repeated three times, so a sign is the same as a place in the row and "three lines of three" are three repetitions. By itself 3 to 4 %. On f66r nothing similar (last glyph of the line 24.2 %; the line above the sign ends with the sign 1 against 2.3).

### 7. f66r: tables more even than chance

| what | observed | at dealing | that much or fewer | that much or more |
|---|---|---|---|---|
| the whole table "glyph anywhere in a word" (G) | 287 | 365 | 0.08 % | 99.9 % |
| peculiarity of lines: repeated signs minus one-off ones | 7.0 | 0.0 | 97.7 % | 2.3 % |
| peculiarity of the lines of the sign `y` | 34.9 | 22.3 | 99.1 % | 0.86 % |
| peculiarity of the lines of the sign `s` | 40.6 | 22.3 | 99.1 % | 1.1 % |
| pairs of words with the same core in two lines of the same sign | 50 | 79.4 | 1.3 % | 98.9 % |
| pairs of identical words in two lines of the same sign | 4 | 8.4 | 11.2 % | 95.0 % |

- **On f66r lines of the same sign are less similar to each other than random lines.** The table of glyphs is more even than 99.9 % of dealings and of all 32 shifts of the column the real position is the most even. The same was said by the quick count in I71 (0.469 against 0.494).
- **It is done by the distribution of signs, not a rule in words:** peculiar lines (first lines of paragraphs, the line `qokeeody qokeody qokeody`, a line of only `daiin dal dol`) have signs that repeat (`y` lines 1, 5, 14, 17; `s` lines 3 and 19), and one-off signs (`169`, `172`, `195`, `l`, `r`, `t`, `p`) stand at ordinary lines of the long last paragraph.
- **Against the reading "the sign is the state of a cipher":** a state would make lines of the same sign more similar (the same word of the source would be written the same only at the same sign). On f66r it is the other way round. On f49v lines of the same sign share cores more (70 against 42.8; 0.96 %), but only in the text as written and the cleaned one (other forms 6.1 to 20.0 %), and it is carried by the core `ch` in the last paragraph, where `y` and `e` repeat.
- I began reading the other end of the tables only after the first run; it is an extra view, not a prediction.

### 8. Do the same signs do the same on both folios?

Common signs (lines of f66r / f49v): `d` 4 / 1, `o` 4 / 3, `p` 5 / 3 (`f` and `p` as one), `r` 1 / 3, `s` 2 / 1, `y` 4 / 5.

| part | sum | equal or more (as written) | other forms |
|---|---|---|---|
| start | 0.132 | 2.7 % | 2.1 to 15.8 % |
| core | 0.071 | 0.96 % | 0.40 to 2.9 % |
| ending | 0.010 | 41.3 % | 32.4 to 58.5 % |
| first glyph | 0.083 | 9.1 % | 3.2 to 10.8 % |
| last glyph | 0.075 | 10.2 % | 10.2 to 22.1 % |
| first glyph of the line | 0.101 | 31.1 % | 60.2 to 60.6 % |
| last glyph of the line | 0.284 | 21.6 % | 22.5 to 25.9 % |

- **The rarest result of the whole work is here (core, 0.96 %), and it stands on one line.** It is pulled by the sign `s`: on f66r 9 words of 22 have the start `d` (41 % against 14 % on the folio) and 7 are without a core, on f49v 2 words of 4. These are lines full of `daiin`, `dal`, `dol`: f66r line 19 (`sair,ol daiin daiin dal dol cheody dair,aly dairal dolarshy,dor`) and the only line of `s` on f49v (`qoteees cheo daiin,dol`).
- **Check:** the same substitution planted under `y` on both folios is seen by this measure in 76 % of runs when it holds in all words, and in 19 to 22 % when in half. The measure between folios thus sees only a full rule.

### 9. Candidates on the lines of the book

In the book the "sign" is the first glyph of a line (lines of paragraphs outside both folios, not the first line of a paragraph, the first word is not counted), the null is first glyphs redealt among the lines of the page. The deviation in spreads of the dealings, six forms of the text (as written / cleaned / careful cut / free cut / separate words / bucket):

| from | sign | what | on the folio | hands 2 and 3 | hand 1 | if the value were a quarter less (more) |
|---|---|---|---|---|---|---|
| f66r | `o` | ending `dy` | 0 against 5.5 | 0.7 / 0.8 / 0.9 / 0.8 / 0.7 / 0.9 | −0.1 / −0.1 / −0.5 / −0.5 / 0.0 / 0.0 | −3.1 / −2.5 |
| f66r | `o` | last glyph `y` | 11 against 19.5 | 1.7 / 1.7 / 1.6 / 1.7 / 1.6 / 1.6 | −0.3 / −0.6 / −0.4 / −0.6 / −0.3 / −0.3 | −10.5 / −7.3 |
| f66r | `sh` | first glyph `a` | 3 against 0.6 | 0.8 / 0.6 / 0.3 / 0.4 / 0.1 / −0.3 | −0.2 / −0.3 / 0.3 / −0.2 / 0.1 / 0.6 | 2.7 / −0.2 |
| f66r | `s` | first glyph `sh` | 0 against 3.1 | 2.3 / 2.1 / 1.7 / 1.7 / 1.9 / 0.9 | 0.4 / 0.4 / 0.5 / 0.8 / 0.5 / 0.2 | −2.6 / −1.5 |
| f66r | `s` | start `d` | 9 against 2.7 | −0.4 / −0.3 / −0.5 / 0.1 / −0.2 / 0.2 | −0.7 / −0.3 / −0.5 / −0.9 / −0.6 / −0.5 | 2.0 / 1.3 |
| f49v | `y` | without a core | 10 against 4.7 | −0.7 / −0.7 / 1.5 / 1.2 / −0.1 / 0.4 | −0.8 / −0.9 / −0.7 / −0.4 / −0.7 / −0.9 | 6.1 / 6.3 |
| f49v | `o` | first glyph `sh` | 4 against 1.2 | −1.2 / −0.9 / −1.0 / −0.8 / −1.1 / −1.0 | 1.0 / 0.9 / 1.1 / 1.1 / 1.0 / 1.0 | 2.9 / 4.6 |
| f49v | `o` | first glyph `ch` | 1 against 6.5 | 0.2 / 0.2 / 0.0 / −0.3 / 0.0 / −0.4 | 1.8 / 1.5 / 1.1 / 1.0 / 1.3 / 1.3 | −5.8 / −5.2 |
| f49v | `p` | last glyph `n` | 0 against 3.1 | −1.2 / −1.0 / −1.1 / −0.8 / −1.0 / −1.0 | 0.3 / 0.4 / 0.2 / 0.3 / 0.3 / 0.3 | −3.4 / 0.3 |
| f49v | `o` | last glyph `l` | 0 against 3.1 | −0.5 / −0.6 / 0.0 / −0.2 / 0.2 / −1.5 | 0.0 / 0.1 / 0.2 / 0.0 / 0.2 / −0.4 | −4.6 / −5.5 |
| both folios | `s` | start `d` | 9 of 22; 2 of 4 | −0.2 / −0.2 / −0.3 / 0.1 / −0.4 / 0.1 | −0.6 / −0.4 / −0.6 / −1.0 / −0.3 / −0.5 | 2.9 / 3.6 |
| both folios | `y` | line ends in `s` | 2 of 4; 1 of 5 | −1.0 / −1.1 / −1.1 / −1.0 / −1.0 / −1.2 | 1.6 / 1.2 / 1.0 / 1.2 / 1.3 / 1.2 | 0.9 / 3.8 |
| both folios | `s` | without a start | 8 of 22; 1 of 4 | −0.1 / −0.3 / −0.1 / −0.4 / −0.3 / −0.6 | 1.1 / 0.8 / 0.4 / 0.7 / −0.1 / 0.6 | −11.8 / −5.8 |
| both folios | `y` | line ends in `y` | 1 of 4; 0 of 5 | 0.3 / 0.2 / 0.3 / 0.3 / 0.3 / 0.2 | −1.0 / −0.5 / −0.2 / −0.3 / −0.1 / −0.1 | −5.5 / −2.9 |

(In the printout there are fifteen rows; `s` first glyph `d` is the same as `s` start `d`.)

- **The book shows no candidate.** The largest deviation (lines beginning with `s` and words in `sh`, 2.3) goes in the opposite direction from the folio. A deficit or surplus by a quarter would give for most candidates 3 to 12 spreads.
- **Shifts of the folio against shifts of the book as a whole:** 20 sums, under 5 % two (f49v against hands 2 and 3, last glyph, 2.4 %; f66r against hands 2 and 3, first glyph, 3.6 %), the others 7.2 to 99.6 %. For f66r against hands 2 and 3 "line ends" comes out the other way (99.6 %, i.e. opposite to the book); it is carried by three one-off signs (`l`, `t`, `p`), not a rule.
- **The first glyph of a line in the words of the same line, in the book:** words that begin with it, hands 2 and 3 1,517 against 1,511 (0.2 spread), hand 1 851 against 807 (1.8; other forms 1.3 to 2.2). For hand 1 it is the same weak trace that I57 and I59 know, nothing new. In the bucket form it comes out higher (2.7 and 3.5), because a piece of the first word sticks there to the second; that is a property of that form, not a finding.

## What the test sees and what not (checks)

Signs dealt randomly among the lines of the folio, a planted rule, the same measures; 100 runs of 200 dealings. The share of runs where the measure comes out under 5 %:

| what is planted (f66r) | whole table of endings | substitution of the last glyph | the most outlying cell | the same words at the same sign | begin with the sign | end with the sign |
|---|---|---|---|---|---|---|
| nothing (signs redealt) | 5 % | 7 % | 6 % | 2 % | 3 % | 4 % |
| nothing (words also redealt among lines) | 5 % | 7 % | 6 % | 3 % | 5 % | 1 % |
| at `y` (4 lines) `-y` is written `-l`, all words | 85 % | 100 % | 100 % | 8 % | 7 % | 100 % |
| the same, half of the words | 26 % | 74 % | 10 % | 5 % | 3 % | 37 % |
| at `s` (2 lines), all words | 32 % | 90 % | 96 % | 6 % | 4 % | 0 % |
| the same, half of the words | 13 % | 10 % | 13 % | 5 % | 6 % | 5 % |
| at `air` (1 line), all words | 9 % | 1 % | 2 % | 6 % | 5 % | 2 % |
| every sign has its own table of endings, all words | 100 % | 29 % | 8 % | 78 % | 3 % | 6 % |
| the same, half of the words | 45 % | 8 % | 8 % | 17 % | 2 % | 3 % |
| a word without a start gets the sign of the line in front, half of the words | 6 % | 5 % | 34 % | 4 % | 100 % | 2 % |
| the same, a quarter of the words | 4 % | 1 % | 12 % | 6 % | 100 % | 4 % |
| a word that ends with the sign is written without it, all words | 65 % | 91 % | 100 % | 17 % | 7 % | 100 % |
| the same, half of the words | 12 % | 36 % | 11 % | 3 % | 5 % | 63 % |

On f49v the same, weaker: full substitution at `y` (5 lines) 65 / 75 / 94 % (whole table / substitution / cell), half 12 / 23 / 11 %; at a sign with two lines 23 / 4 / 16 %; own table of endings 100 % and 60 %; a sign before a quarter of the words 100 %; a sign omitted at the end 100 % and 54 %; empty runs 1 to 7 %.

What follows from this for both folios:

- **It fails reliably:** a sign is added before the words of a line (even before only a quarter); a sign is not written at the end of the words of a line, in all words; at a sign with four lines one ending is written as another, in all words; every sign has its own table of endings for all words.
- **It fails weakly:** the same in half of the words (26 to 74 % depending on the measure).
- **Open, the test does not see:** anything at a sign with one line (nine signs of sixteen on f66r, among them all the numbered ones); a rule in a quarter of the words other than an added sign; a rule that changes the meaning and leaves the forms of words; a rule that is read from two signs of a block together.

**A map for the hypothesis with a state:** state = the sign of the line; unit = a word (its ending, start); test = the whole table of a part and shared words. A state that rewrites the endings of all words would be seen by the tests in 100 % and 78 to 85 % of runs; on f66r the table of endings is at 88.3 % and the sharing goes the opposite direction. A state of the line that moves the endings of most words is thus not on f66r; a state that leaves the forms this test does not see.

## Errors that the check caught

- **The first run:** the measure "the rarest cell" ranked the observed table among the dealings without it and the dealings among the dealings including itself; in runs without a rule it "saw the rule" in 65 % (f66r) and 38 % (f49v). The printout `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run_first.txt`.
- **The second run:** after aligning the ranking the measure saw nothing even where the rule was in all words (the rank among 201 tables saturates for hundreds of cells). Now the distance of the count from the average is measured in spreads of the dealings (after the square root); empty runs 2 to 6 %, a full rule at a sign with four or five lines 94 to 100 %.

## How many things I tried

147 measures on the text as written (each in five to six other forms, which are not counted): 16 whole tables, 16 peculiarities of lines, 2 most outlying cells, 8 substitutions, 4 shared words, 26 measures "the sign itself", 2 "the sign before the first word", 10 measures of blocks, 7 between folios, 20 shifts against the book, 6 "first glyph in a line of the book", 30 candidates in the book. Under 5 % twelve (expected 7.4), under 1 % one (expected 1.5). The twelve rarest:

| where | measure | rarity |
|---|---|---|
| both folios | the same shift at common signs: core | 0.96 % |
| book, hands 2 and 3 | candidate from f66r: `s`, first glyph `sh` (opposite direction from the folio) | 1.0 % |
| f66r | peculiarity of the lines of the sign `y` | 1.7 % |
| f49v | pairs of words with the same core in lines of the same sign | 1.9 % |
| f66r | peculiarity of the lines of the sign `s` | 2.2 % |
| f49v | shift as in the book (hands 2 and 3): last glyph | 2.4 % |
| f66r | pairs of words with the same core in lines of the same sign (fewer) | 2.5 % |
| both folios | the same shift at common signs: start | 2.7 % |
| f49v | words that begin with the sign, line under the sign (fewer) | 3.5 % |
| f66r | shift as in the book (hands 2 and 3): first glyph | 3.6 % |
| f66r | peculiarity of lines: repeated signs minus one-off ones | 4.6 % |
| f49v | peculiarity of the lines of the sign `e` | 4.9 % |

The deficit of words ending with a ring item (theory 1) is in this count at 7.4 % (both ends); 3.7 % holds for the direction that the theory predicts. The measures overlap (five of the twelve are the same thing: repeated signs of f66r at peculiar lines), so "12 instead of 7.4" is not a surplus of findings.

## Limits

- Two folios, 32 and 26 lines, 294 and 143 words. Seven signs per folio have at least two lines, at most five.
- On f49v the column is a fixed row repeated three times; redealing signs among lines there is not quite a fair null (a sign is a place in the row) and the shift of the column has only 26 positions.
- On f66r the pairing of signs and lines 18 to 32 stands on heights from the scan (there is one more sign than lines); I did not try another pairing.
- The merging `f` = `p` and `@192` = `r` on f49v is taken from `column_f49v.py`; by the scan (`rada_znacek.md`) the "two" and `r` are two shapes.
- Candidates into the book are chosen by the text as written. In the book the "sign" is the first glyph of a line, which is an assumption, not a finding.
- The reading of the other end (tables more even than chance, "opposite to the book") is a view after the first run.
- Ring items: five of fifteen cannot end a word, so the measure of blocks stands on ten blocks.
- No independent review.

## What I would try next

1. **Theory 1 on a second reading:** to recount the deficit of words ending with a ring item for neighbouring alignments of the column of words with the ring (I70 has only one) and for the reading of `l` at 315° as `x`; when the trace holds only for one alignment, it is the same search as I70 and is multiplied by its 388 tries.
2. **Signs by pairs:** a block has two to three signs; a rule may read a pair (like `o d` → `okeeod` in the third ring). To try the words of a block against the pair of its signs, with a dealing of groups among blocks.
3. **f49v, the end of a line and the place in the row:** whether lines at the same place of the row `p o r y e ɔ` end the same can be measured only on three repetitions; it would be worth looking on the scan whether the last words of the lines at `y` (`dam`, `chokag`, `qokg`, `s`) are not written differently from the rest of the line.
4. **Why peculiar lines of f66r have repeated signs:** `y` at the first two lines of a paragraph and at the line with three `qokeody`; to try whether the sign goes with the position of the line in the paragraph (first, last, inner) better than with its words.
