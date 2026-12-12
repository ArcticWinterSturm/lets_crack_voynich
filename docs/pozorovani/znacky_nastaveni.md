# Setting marks in the transcription: where else a row, key or counter may be

*Observation, 2 Oct 2026. RemoteFox's task: find in the transcription further places where the scribe could have written down the setting of the aid (a row of marks with a fixed order, a key, a counter, a mark at a line), or show that there are none. Transcription `data/ZL3b-n.txt`. Script `scripts/archive/analysis/setting_marks.py`, its output `data/results/2026-10-02_setting_marks/setting_marks_run.txt`. What we know about rows from elsewhere: `docs/pozorovani/cisla.md`, `docs/pozorovani/rada_znacek.md`, and the inspection of scans `docs/pozorovani/okraje_skenu.md`.*

Run from the directory `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/setting_marks.py` (the whole in under 3 minutes; single parts: add `loci`, `vertical`, `ring`, `notes`, `rare`, `lone` or `heads`).

> !! **Candidate.** The transcription contains no new place with a row of marks in a fixed order. The same search that by itself finds the column on f49v and the ring on f57v (both 0 of 1000 shufflings) finds nothing further that a shuffled text would not find too. The only thing that survives shuffling and is new is not a place, but a property of the whole text: the first sign of a line alternates below each other with a prevailing direction (after `q` comes one line lower `ch` 37 times, the other way 12 times; asymmetry 130 against 77 ± 10 at a random turn, 0 of 1000). It behaves a little like a mark that steps, but it does not form a fixed cycle.

![A column of single signs at the lines on f49v, crops one sign at a time](../../images/cisla/f49v_sloupec_26.jpg)

## Verdict

1. **Two known places the search confirms, a third it does not add.** Among all loci of one sign and all runs of single signs in the text only f49v (a six repeated twice whole, p 0.001) and f57v (eighteen signs in a row return, p 0.001) have a repeated row. The column on f66r, the marks on f76r, f75v and f69r repeat no row.
2. **The order `o r y e` nor `p o r y e` returns vertically anywhere.** Neither in the first signs of lines, nor in the second, nor in the last, nor in the first signs of labels and paragraphs: everywhere 0 occurrences. Likewise a piece of the row of f57v of four signs is nowhere else, horizontally or vertically.
3. **The first sign of a line is governed by the line above it and has a direction.** That the project knows (E12), the direction is new. It is the nearest thing to "a mark at a line that moves", but the ratios are 2 to 3 to 1, not a fixed row.
4. **Rare signs do not stand in a regular step.** At the edges of lines there are more of them than chance gives, but they are known final forms and ornamental first signs of pages, each time a different code.
5. **Lone signs in the text have no regular place or step.** The best page (f79r) is found by the same search on a shuffled text in 77 cases of 1000.
6. **There is no header of a page or [sheet](../archiv/EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu).** The first sign, the first word and the first line are not the same on pages of one sheet more often than when pages of the same section and the same hand are shuffled.

## What was searched and how

Seven searches over the whole transcription, each as one function of the script. The sign `f` is read everywhere as `p` (the project has them as freely interchangeable, B1). A certain and an uncertain space are both taken as a space.

| no. | what | where | against what |
|---|---|---|---|
| 1 | loci of one sign, runs of three and more one-sign words inside a locus, runs of the same sign | all loci including circles and rays | signs of the same row shuffled |
| 2 | the first, second and last sign of a line read vertically; the first sign of labels; the first sign of paragraphs by page and in the order of pages | 202 pages with at least 6 lines of text, 4107 lines; 43 pages with labels; 740 paragraphs | lines shuffled inside a page, a second time with the starts of paragraphs in place; pages shuffled inside a section |
| 3 | pieces of the row of f57v horizontally and vertically; words whose signs go in the order of the row | the whole transcription except the ring itself | the same signs of the row in 1000 random orders |
| 4 | notes of transcribers about margins, marks, numerals and foreign hands | lines `#` and insertions `<!...>` | reading and sorting |
| 5 | rare signs (85 codes `@NNN;` and the letters `x b v j u z`, 279 occurrences together) at the start and end of a line, locus, paragraph; a regular step of lines | the whole transcription | a word with a rare sign at a random place of the page; the same number of lines selected randomly |
| 6 | one-sign words in the text (1150 pieces): place in a line, step of lines, order | lines of paragraphs with three and more words | the average of the manuscript; randomly selected lines; shuffled order |
| 7 | the first sign, the first two signs, the first word and the first line of a page against the sheet and the quire | 207 pages with text | values shuffled between pages of the same section and the same hand |

**How to deal with the fact that many places are searched.** For every page or row it is counted how many times of 1000 shufflings the same or more comes out (that is p). Then the same search is run on each of the 1000 shuffled manuscripts whole and it is counted in how many of them a page at least as exceptional as the best real one is found. When that number is large, the finding is not a finding, even if its own p were small. In the output it is the line "shuffled manuscripts with … as strong as the best".

## Candidates

Sorted from the strongest. The first two are known places; they are here because they show what a finding that passes the check looks like.

| no. | place | what is there | how strong against shuffling | what it could be | what against |
|---|---|---|---|---|---|
| 1 | f49v, left margin | 26 loci of one sign, the six `p o r y e @140;` twice whole | a repeated row of length 6, shuffled average 1.81; p 0.001; an equally exceptional row has 1 shuffled manuscript of 1000 | a written row or key (known, `docs/pozorovani/cisla.md`) | it does not number the lines in order, the gaps between the sixes are not equal |
| 2 | f57v, second ring | 68 single marks, a row of seventeen four times | a repeated stretch of 18 signs, shuffled average 2.21; p 0.001 | a scale or alphabet of the aid (known) | `r` and `v` are in the row twice; there is nothing to count next to it |
| 3 | the whole text, the first sign of a line | one line lower the same sign almost never stands (267 pairs, shuffled 492 ± 19); two lines lower on the contrary more often (569 against 492 ± 19, 0 of 1000); the transitions have a direction: `q` above `ch` 37 times and the other way 12 times, `q` above `y` 41 to 18, `y` above `d` 58 to 33, `q` above `sh` 37 to 18, `o` above `s` 26 to 11 | asymmetry of transitions 130, at a random turn of every pair 77 ± 10, 0 of 1000; counted only from the fourth line of a paragraph (1366 transitions) | the letter before the first word of a line (E3) as a mark of the line that moves in a prevailing order; the same idea as the column on f49v, only written in the line | it is not a fixed cycle: the best vertical four `o q o q` stands 10 times (expected 1.5 to 1.7), and a four that strong is found by 21 to 44 shuffled manuscripts of 1000; the triple `q y d` stands 9 times down and 3 times up. By E14 that letter is selected by the word to which it is attached, so the direction may be only a shadow of word order |
| 4 | f57v, the row read from `o` | the order of the row agrees with the order of signs in words: neighbouring signs inside words stand in the order of the row in 85.6 %, in a random order of the same signs 49.8 % | 10 of 1000 random orders; words of four and more signs in the order of the row 55 occurrences against an average of 10 (29 of 1000) | the row could be sorted by the place of a sign in a word (`o` first, `y` almost last), i.e. by the steps of the aid | it is done mainly by `o` at the start and `y` near the end; the ring has no start, and without a fixed start it comes out in 63 and 214 cases of 1000; the fourth ring with another order gives 90.9 % |
| 5 | f70r1, start of the outer ring (`f70r1.1`) | nine `o` right after each other, before them three illegible signs, after them `lar` | the only run of four and more equal signs in the whole transcription except `e` (that stands four times in a row in 9 places); it cannot be shuffled, it is one piece | a counter or tally marks of a scale | on the scan it is a dotted arc that passes into circlets and then into pale text; it may be only an ornamental start of the ring. Described in `docs/pozorovani/okraje_skenu.md` |
| 6 | f66r, left margin | 33 loci of one sign and a column of 15 words | no row: the longest repeated stretch 2 signs, shuffled average 1.94; p 0.906 | a mark at a line with a value that repeats irregularly (known) | without the order it cannot be said whether it is a setting or letters of words written vertically |
| 7 | f76r, f75v, f69r | 9, 6 and 5 loci of one sign (`s d q s o l k r s`, `s l l o r s`, `y d o l s`) | inside, no repetition; pieces of three signs common to two different rows of single signs there are 7 in the manuscript, shuffled 3.43 (47 of 1000): `d o l` (f57v.2 and f69r), `o l s` (f13v.4 and f69r), `l o r` (f102v2.19 and f75v), `y d o` (f66r and f69r), `y o d`, `o l r`, `o r a` | marks of sections; a weak hint that single signs hold among themselves the order `o` before `l` before `r`, `s` | the limit 47 of 1000 with a single test carries nothing; a common piece of four signs there is none; the order `o l r` is also a common order of signs in a word |
| 8 | f102v2.19 and fRos.62 | in an ordinary line six one-sign words in a row `o l o r o l`; in the ring of rosettes `s y o d` and right after `x k r` | nothing that could be measured: length 6, only the pair `o l` repeats (p 0.354) | a short row inserted into the text | `o l`, `o r` are the most common pieces of split words (F14); some spaces are uncertain in the transcription |
| 9 | f79r | 5 of 12 lone signs stand as the first word of a line (the average of the manuscript 9.2 %) | p 0.002; at the same search over 122 pages an equally strong page is found in 77 shuffled manuscripts of 1000 | a mark before a line (`y` before `f79r.20` and `f79r.28`) | failed the check; `y` before the first word is the known extra letter (E3) separated by a space |
| 10 | f78v, f42v, f49v (text) | vertically a row repeats twice on a page: second signs `sh o e ch o e` (f78v), first signs `sh q ch o` (f42v); on f49v the last nine lines begin `q ch o q ch o q ch y` | p 0.003 to 0.005 per page; an equally strong page has 152 to 223 shuffled manuscripts of 1000 | a local stepping of the first mark of a line | failed the check; `q`, `ch`, `o` below each other is exactly the most frequent path from point 3 |

To point 3 in more detail, because it is the only new result that passed the check. There are 14,505 pairs of the same vertical triples in the first signs of lines in the manuscript, after shuffling lines inside a page 10,177 ± 189, and when the starts of paragraphs stay in place, 10,801 ± 194 (in both cases 0 of 1000). Fours 1885 against 1238 ± 48, fives 245 against 142 ± 14. For the second sign of a line the same shows only two and three lines lower (859 against 777 ± 22 and 819 against 749 ± 20), for the last sign of a line not at all (976 against 969 ± 22). The link thus sits at the start of a line, not at its end. That agrees with E12 and E13; new is that the transition has a direction and that it is visible even deep in a paragraph, where the order of the line no longer decides (P31).

## What was searched and not found

- **`o r y e` and `p o r y e` vertically:** 0 occurrences in the first, second and last signs of lines, in the first signs of labels and paragraphs. Not even the triples `o r y`, `r y e`, `p o r` anywhere (expected 0.0 to 1.8). A line of text hardly begins with `e`, so the column on f49v has no twin in the text.
- **A piece of the row of f57v of four and more signs:** 0 horizontally (random orders average 1.26) and vertically. The only triple of the row that occurs in the text is `o l d` (678 times), which is a common start of a word.
- **A repeated row in the first signs of paragraphs:** in the order of pages 3743 equal triples against 4007 ± 211 when pages are shuffled inside a section; the longest row standing twice has 12 signs, shuffled average 11.8. Paragraphs begin with `p` 365 times, `t` 172 times, `k` 78 times of 740, and their order is random.
- **A row in the first signs of labels:** the best page f102v1 (`o d y` twice) p 0.060; 641 of 1000.
- **A repeated row in the second and last signs of lines:** the number of equal vertical triples, fours and fives as after shuffling (363 to 684 of 1000).
- **A rare sign in a regular step of lines:** 20 cases with three and more marked lines; the best f105v (lines 11, 19, 27, step 8) p 0.042; an equally strong case is found by 246 shuffled manuscripts of 1000.
- **A rare sign as a mark at the edge of a line:** at the end of a line 19 (expected 7.5 ± 2.5, 0 of 1000), but these are the final forms `u` and `@175;` (five each) and a sign similar to the two `@243;`, all known. At the start of a line 13 (expected 6.6 ± 2.4, 14 of 1000); 7 of them open a paragraph and 5 a whole page (`f42v.1`, `f47r.1`, `f78v.1`, `f87v.1`, `f105r.1`), each time with a different code. That is an ornamental first sign, not a mark that would return. The only code that stands at the start of a line twice is `@135;` at `f10r.11` and `f10r.12`.
- **A lone sign at a fixed place of a line:** the first word of a line 9.2 %, the last 9.6 %, a random place would give 11.0 %. A page with a striking surplus at the end of a line there is none (923 of 1000).
- **A lone sign in a regular step:** the best f113r (6 lines by four from line 27) p 0.031; 697 of 1000. For one particular sign the best `r` on f113v (lines 29, 35, 41) p 0.022; 315 of 1000.
- **Lone signs in a fixed order:** the best f89r2 (`s s o` twice) p 0.081; 748 of 1000.
- **Header of a sheet or quire:** the same first sign on pages of one sheet 115 pairs against 110.5 ± 6.7 (272 of 1000); the same first word 1 pair against 0.8; the first lines of pages of one sheet do not share words more than by chance (347 of 1000). The same first sign in one quire 513 against 482.8 ± 13.9 (28 of 1000) is the only number under 50 of the thirteen measurements of this section, i.e. nothing. The first signs of pages of one quire read in order repeat no row (788 and 543 of 1000) and there is in them no piece of the row of f57v or f49v.

## Notes of transcribers

All 87 lines `#` and 65 insertions `<!...>` that the script selected are in the output in part 4. Sorted by who most probably wrote the mark:

| who | page | what the note says |
|---|---|---|
| original scribe | f49v | "key-like sequence"; a column at the lines (known) |
| original scribe | f57v | "key-like sequences", four rings; the word outside the ring perhaps "start here" |
| original scribe | f66r | "key-like sequence"; single signs left of the text, not exactly one per line, and left of them occasionally a word |
| original scribe | f76r | "key-like sequence" `sdqsolkrs` at the margin |
| original scribe | f75v | [the last sign of the first five lines aligned below each other](../../images/znacky/f75v_znaky_za_radky.jpg), read `slors` |
| original scribe | f58r | at each paragraph a star with six, seven and eight points; "in the last paragraph I sense a row as a key", most lines are said to have an extra first sign |
| original scribe | f1r, f8r, f9r | last words of paragraphs aligned to the right ("signatures?") |
| original scribe | f67r2 | the outer circle and 12 pieces of text in red ink; a line that perhaps marks the start of the text |
| original scribe | f68v3, f69r, f71r | a mark of the start of the circular text |
| original scribe | f65v, f34r | text in two columns next to a plant, on the right shifted by a line |
| later hand | f1r | [on the right margin a row as a key](../../images/znacky/f1r_pravy_okraj.jpg), probably the Latin alphabet `a` to `r` without `j`, added after the text; below a signature |
| later hand | f8v to f103r | marks of quires 1 to 20; folio numbers |
| later hand | f70v1, f70v2, f71v and other parts of the zodiac | names of months in Latin script (`Mars`, `Abril`, `May`) |
| later hand | f17r, f66r, f66v, f86v3, f116v | foreign writing: a line at the top, words at a lying figure, four lines on the last page |
| later hand | f67r1, f67r2, f68r1 to f68r3, f70r1, f70r2 | a small letter `a`, `b`, `c` in the corner of every part of a folded folio; by `docs/pozorovani/okraje_skenu.md` in pencil by a modern hand |
| unclear | f49v | [numerals 1 to 5](../../images/cisla/f49v_cislice.jpg) left of the column, from the second line |
| unclear | f1r | a thick sign similar to an underlined 29 after the first line (`@254;`) and thick foreign signs at the start of the second and third paragraph (`@252;`, `@253;`) |
| unclear | f57v | the sign of Saturn in the lower right corner (`@255;`) |
| unclear | f66r | a sign like a lying two in the lower right corner |

Of the notes that speak of a key the search did not confirm a single extra one. The suspicion at f58r does not show in the first signs of lines: the last paragraph begins with lines on `k y y o y o o s y d s o s d y d`, no row returns there and the page is not among the striking ones.

## Places to look at on the scan

1. **f1r, the starts of the second and third paragraph and the end of the first line.** Three thick foreign signs (`@252;`, `@253;`, `@254;`). They are the only marks at the start of a paragraph that the transcription expressly marks as another writing. Question: the same ink as the text, or as the red signs on the margin?
2. **f49v, [numerals 1 to 5](../../images/cisla/f49v_cislice.jpg).** The age of the numerals stays undecided. Plus the last nine lines of text: they begin `q ch o q ch o q ch y`, i.e. a triple three times below each other next to the end of the column. Do the first signs of those lines stand separately from the word?
3. **f70r1, the start of the outer ring.** [Count the circlets](../../images/znacky/f70r_rada_krouzku.jpg) (the transcription has 9, in the crop I see 11 to 12 and before them dots) and compare with the number of parts of the drawing.
4. **f58r, the last paragraph.** The transcriber senses a key and an extra first sign at most lines. Does the first sign of a line stand separately, as on f49v?
5. **f79r, lines 20 and 28; f113r, line 35.** A lone `y` (on f113r `y sh s`) before a line. Is it a mark at the margin, or just a wide space?
6. **f102v2, line 19.** Six single signs `o l o r o l` in the middle of a line. Are the spaces real?
7. **Rosettes, ring `fRos.62`.** After an interruption by the drawing `s y o d`, then a word and `x k r`. The sign `x` stands alone elsewhere only on f57v and f66r.
8. **f10r, lines 11 and 12.** Two lines under each other begin with the same rare sign `@135;`.
9. **f57v and f66r, lower right corner.** The sign of Saturn and the lying two: the same hand and ink as the text?
10. **f75v, the first five lines.** [Six aligned signs](../../images/znacky/f75v_znaky_za_radky.jpg) after the ends of lines (`s l l o r s`); by `docs/pozorovani/okraje_skenu.md` the last is in a darker ink.

## What I am not sure about

- **The direction in point 3.** The test takes only lines from the fourth in a paragraph, so that the direction is not made by the known position in a paragraph (P31). Whether the composition of first signs changes also deeper in a paragraph or toward the end of a paragraph, a part of the asymmetry may be this. I did not verify it separately by hands or sections.
- **Paragraph boundaries.** I take them from the mark `<%>` in the transcription. Where the transcription did not mark a paragraph, shuffling with "starts in place" does not protect it.
- **Spaces.** A certain and an uncertain space I take the same. Runs of single signs in the text (f102v2.19, f79r) stand on that.
- **Point 4.** The order of the row of f57v against the order of signs in a word depends on where the ring starts. I take the start by the transcription (at the word outside the ring). Four measurements of this kind gave 10, 29, 41 and 63 of 1000, the fifth 214; together that is weak.
- **Scans.** I myself looked only at f70r1. Everything else in the list of places is from the transcription and from `docs/pozorovani/okraje_skenu.md`.
- **What the search cannot see.** Marks that the transcription did not record (dots, commas, parts of drawings), and rows longer than a page that would go across the boundary of pages elsewhere than in the first signs of paragraphs and pages.
