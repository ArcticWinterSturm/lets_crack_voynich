# f57v: what the items "marks + word" say

> !! **In brief.** I went through the items "one to three single signs and a word after them" (all of them: 20 by the scan, 15 by the transcription) with 32 rules, and compared each with a control. The word after the marks is not composed of the marks and the marks do not determine it: no rule of the type "starts, ends, contains, can be glued" came out better than chance. Three other things came out. The marks stand before long words (4.85 signs against 3.73 for the other words of the rings; by chance in 0.10% of cases). A group of marks ends with the same sign as the word **before** it (3 of 14, on f66r the same 4 of 15, both places together by chance in 0.3 to 1.8%); in ordinary text a free sign on the contrary avoids this. And the single signs on f57v are not the same as free signs elsewhere in the manuscript: half of those are a chipped-off beginning of the next word, these are not. A key "mark → value" or coordinates in a 17 × 17 table do not follow from this.

Status 5 Oct 2026. Script `scripts/archive/analysis/f57v_items.py`, output `data/results/2026-10-05_f57v_items/f57v_items_run.txt`. RemoteFox's question: "Doesn't the text tell you anything?" and the conjecture that the page is a key (a wheel and one more permutation to it, the centre as instructions). This is the reading of one reader over twenty items and then counting; where it is an impression, I write that it is an impression. The angles and the division into pieces I take from `data/f57v_prstence.tsv` (a measurement of the scan, `docs/pozorovani/f57v_kotouc.md`), I did not read anything on the scan anew.

## The items

Square brackets are single signs. The angle is from the first mark to the end of the word (0° at the top, clockwise). "Elsewhere" is how many times the word stands in the manuscript outside f57v. The parts of the word are beginning, core and ending according to `scripts/word_parts.py`.

| locus | angle | marks | word | word before the marks | elsewhere | beginning / core / ending | in the transcription |
|---|---|---|---|---|---|---|---|
| f57v.2 (1st ring) | 308° to 318° | `[v]` | `sal` | (beginning of the ring) | 48 | `s` / – / `al` | yes, as `saly` |
| f57v.2 | 319° to 331° | `[y]` | `soeos` | `sal` | 0 | `s` / `oeos` / – | no (`sal,y`) |
| f57v.2 | 351° to 6° | `[o][d]` | `soefchees` | `okees` | 0 | `s` / `oefchees` / – | yes |
| f57v.2 | 6° to 21° | `[l][g]` | `sos` | `soefchees` | 4 | `s` / `os` / – | no (`l,g`) |
| f57v.2 | 37° to 52° | `[f][o]` | `rkedam` | `defo` | 0 | – / `rked` / `am` | yes |
| f57v.2 | 55° to 67° | `[sh]` | `ofol` | `rkedam` | 0 | `o` / `f` / `ol` | yes |
| f57v.2 | 96° to 112° | `[s][y]` | `daiir` | `yty` | 24 | `d` / `aii` / `r` | yes |
| f57v.2 | 159° to 175° | `[a][r]` | `opaiin` | `pchchy` | 15 | `o` / `p` / `aiin` | yes |
| f57v.2 | 196° to 209° | `[v][r]` | `okeey` | `karody` | 183 | `o` / `k` / `eey` | no (`v,r,okeey`) |
| f57v.2 | 248° to 268° | `[d][o][l]` | `shkeal` | `okal` | 0 | – / `shke` / `al` | yes |
| f57v.2 | 282° to 296° | `[o][k]` | `sher` | `das` | 0 | – / `she` / `r` | yes |
| f57v.2 | 298° to 306° | `[s]` | `aiin` | `sher` | 501 | – / – / `aiin` | no (`s,aiin`) |
| f57v.4 (3rd ring) | 356° to 20° | `[o][d]` | `okeeod` | `shes` | 0 | `o` / `keeod` / – | yes |
| f57v.4 | 22° to 46° | `[l][o]` | `lkeeol` | `okeeod` | 2 | – / `lkee` / `ol` | yes |
| f57v.4 | 91° to 120° | `[s][y]` | `chedaiin` | `aros` | 38 | – / `ched` / `aiin` | yes |
| f57v.4 | 124° to 142° | `[k]` | `eeety` | `chedaiin` | 0 | – / `eeet` / `y` | yes |
| f57v.4 | 147° to 169° | `[x]` | `deeodal` | `eeety` | 0 | `d` / `eeod` / `al` | yes |
| f57v.4 | 199° to 220° | `[ch']` | `kedar` | `tchor` | 3 | – / `ked` / `ar` | yes |
| f57v.4 | 233° to 253° | `[@172]` | `daiin` | `dal` | 847 | `d` / – / `aiin` | yes |
| f57v.4 | 292° to 315° | `[v]` | `daiin` | `daro` | 847 | `d` / – / `aiin` | no (end of the ring, the word is the first word of the ring) |

I count with two sets. The **scan** (20 items) is every run of single signs with a word after it as the pieces are measured on the scan. The **transcription** (15 items) are only the items that the transcription itself separates; the first in it is `[v] saly`. Where the sets differ, I give both numbers.

The fourth ring (f57v.5) has no items of this shape: it has three long runs of signs and after each a short word (`[o][v][l][r][m] aiin`, `[d][@170][c][f][s][y][l][k][x][l][r][@171] ar`, `[o][r][a][t][l][s][d][y] dar`) and then four long words in a row. I take it separately.

## How I read it

Before I counted anything, I looked at the items for a long time and wrote down what occurred to me. Everything that could be put as a rule is below with its result; here is where those rules came from.

**A word composed of marks.** The first thing that offers itself: the marks are the edge of the word (`[o][d] okeeod` starts with `o` and ends with `d`). That was already computed and does not hold; for the other items it does not fit at all (`[f][o] rkedam` has neither `f` nor `o`). I tried weaker forms: the word at least contains the marks; the marks and the word written together give a word that the manuscript knows (`[sh] ofol` → `shofol`, that word really stands on f66r; `[s] aiin` → `saiin`); the marks backwards (`[l][o] lkeeol` → `olkeeol`, and in the middle of the page stands `olkeedal`); the marks as a wrapper (the first before the word, the last after it).

**The marks as a beginning broken off from the word.** Several words after marks start with a sign with which the words of the manuscript almost never start (`rkedam`, `lkeeol`, `eeety`, `kedar`), and lack a beginning (`sher`, `shkeal`, `chedaiin`). As if a piece at the front were missing from them and stood separately. In ordinary text it is often so: a free sign before a word is often its chipped-off beginning.

**The marks belong to the word before them.** This I saw only on the third look: `defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`. A group of marks ends like the word that stands before it; for `defo` it repeats both last signs. And that is exactly the weak observation from f66r: the word there stands to the left of the sign, so in reading before it, and four times of fifteen it ends in that sign (`rary`·`y`, `sals`·`s`, `salf`·`f`, `fary`·`y`). The rule "the word before the mark ends in it" I thus do not invent on f57v, I carry it over from f66r and f57v is its independent test. To be honest: I knew the direction from f66r, but that the last mark of the group should decide I chose only when looking at the items.

**A group of marks as a small word.** `[a][r]`, `[d][o][l]`, `[s][y]`, `[l][o]`, `[o][d]`, `[o][k]`: written together they are short words that the manuscript knows (`ar` 401 times, `dol` 109 times, `sy` 37 times). The first mark tends to be a sign with which words start (`o`, `s`, `d`, `a`), the last a sign with which they end (`d`, `y`, `r`, `l`). So they could be short words written by letters, "spelled out".

**A table and coordinates.** Two marks of seventeen as the row and column of a table. With twenty items only one thing can be checked: the same mark in the same place should give something the same on the word. The same pair returns twice (`[o][d]` and `[s][y]`, each in both the first and third ring almost above one another) and the words at it are `soefchees` / `okeeod` and `daiir` / `chedaiin`. The second is similar (`daii` + one sign), the first not.

**A worked example.** A word, a setting, a result: `okees [o][d] soefchees`, `okal [d][o][l] shkeal`, `okeeod [l][o] lkeeol`. The last pair looks like an edit (from `okeeod` swap the edges and you have `lkeeol`), `okal` and `shkeal` have `k…al` in common. Then the word after the marks would be a modified copy of the word before them.

**Two rings as two versions of the same.** While going through the bands I noticed that above each other stand not only the marks `o d` and `s y`, but also the words: `rkedam` in the first ring (44° to 52°) and `dkedar` in the third (49° to 64°); after the first word after `o d` there follows `[l][g]` in the first ring and `[l][o]` in the third; `daiir` above `chedaiin`. As if the first and third ring were two versions of one text.

**The fourth ring.** The row of seventeen read with a step? Or the marks of the first and third ring written out without words? In the fourth ring runs `s y l k x`, in the third `[s][y] chedaiin [k] eeety [x] deeodal`, so `s y k x` in the same order.

**Which words get marks.** Are the words after marks different from the other words of the rings: rarer, longer, without a beginning?

**Are they special signs at all?** In ordinary text free single signs are 3% and almost all are `s`, `y`, `l`, `o`, `r`, `d`. If the marks on f57v take from the same stock and behave the same, the page is only a place where there are many of them. If not, they are something else.

## Rules, counts, controls

Two controls for the rules over the items: **(a)** the groups of marks dealt anew among the items (the words stay, 10,000 times), **(b)** every word replaced by a random word of the manuscript with the same number of signs (2,000 times). For each there is the average and in brackets the share of runs where it came out the same or more than in reality. The numbers are for the set "scan" (20 items); the set "transcription" (15) is in the last column.

### Is the word composed of the marks, or determined by them?

| no. | rule | fits | check (a) | check (b) | transcription: fits, (a), (b) |
|---|---|---|---|---|---|
| 1 | the word starts with the first mark | 2 | 1.77 (54%) | 1.21 (35%) | 2; 41%; 29% |
| 2 | the word ends with the last mark | 2 | 1.09 (30%) | 1.89 (62%) | 2; 21%; 38% |
| 3 | the word contains all its marks | 2 | 1.60 (50%) | 2.77 (83%) | 2; 53%; 69% |
| 4 | the word contains at least one mark | 5 | 6.40 (88%) | 8.37 (99%) | 5; 76%; 98% |
| 5 | marks + word together is a word of the manuscript | 2 | 1.55 (50%) | 1.83 (61%) | 1; 50%; 75% |
| 6 | marks backwards + word is a word of the manuscript | 2 | 2.10 (71%) | 1.64 (53%) | 1; 65%; 68% |
| 7 | first mark + word + last mark is a word | 0 | 0.10 | 0.02 | 0 |
| 14 | the number of marks and the length of the word | correlation +0.24 | so far from zero in 34% | | +0.18; 64% |
| 15 | the same first mark → the same first sign of the word, the same last → the same last sign | 0 of 18 pairs | 2.16 (100%) | | 0 of 8; 0.79 |
| 16 | the same group of marks → a similar word | similarity 0.33 (3 pairs) | 0.20 (15%) | | 0.38 (2 pairs); 11% |

**None of this came out.** All the rules "the word is from the marks" fit two items (`okeeod`, `lkeeol`, once `shkeal`), as many as when the marks are dealt anew. Rule 4 even comes out under the control (5 against 6.4 to 8.4): the word after the marks rather **does not contain** its marks. The same mark does not give the same word edge even once of the eighteen possible pairs. Limits: a table where the marks determine the inside of the word or the whole word without a visible resemblance cannot be recognized from twenty items; I exclude only the readings where the relation is visible in the signs.

### Do the marks belong to the word before them?

| no. | rule | fits (scan, of 19) | check (a) | check (b) | transcription (of 14): fits, (a), (b) |
|---|---|---|---|---|---|
| 8 | the word before the marks ends with one of them | 4 | 2.76 (28%) | 1.87 (9.7%) | 4; 1.87 (7.6%); 1.33 (2.1%) |
| 9 | the word before the marks ends with the last mark | 3 | 1.49 (18%) | 1.48 (16%) | 3; 0.86 (4.1%); 1.09 (6.9%) |
| 10 | the word before the marks contains all the marks | 2 | 2.00 (63%) | 1.81 (58%) | 2; 37%; 45% |
| 11 | the word before + marks together is a word | 1 | 0.74 (58%) | 1.27 (80%) | 0 |
| 12 | the word before ends with the sign with which the word after the marks starts | 2 | 2.00 | 0.72 (15%) | 1; 42% |
| 23 | the word before the marks and the word after them are similar to each other | 0.233 (18 pairs) | neighbouring words without marks 0.192; as high in 28% | | |

Items where rule 9 fits: `defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`; rule 8 adds `aros [s][y]`.

- **On f57v alone it is weak.** Three of fourteen with an expected 0.9 to 1.1 is chance in 4 to 7% of cases, in the set by the scan in 16 to 18%.
- **On f66r the same comes out:** the word ends with the sign by which it stands 4 times of 15 (with the words dealt anew 1.67; the same or more in 3.3%).
- **Both places together** (rule 32): 7 of 29, with a deal at both places 2.54, the same or more in **0.32%**; with the set by the scan 7 of 34 against 3.17, in 1.8%.
- **In ordinary text it is the other way round** (rule 30, below): a free sign inside a line coincides with the end of the word before it in 5.2% of cases, with the signs dealt anew in 13.1%. An ordinary free sign thus avoids the end of the previous word; the marks on f57v (16 to 21%) and the signs on f66r (27%) do not.
- The "worked example" (rule 23) did not come out: the word after the marks is not more similar to the word before them than neighbouring words without marks are to each other.

This is the only idea that came out on f57v and at the same time on f66r. Weight: there were 32 rules and with variants over a hundred comparisons, so several values below 5% come out by themselves. In favour speaks that the direction was given from f66r in advance; against, that "the last mark" was my choice after looking at the items and that the number stands on three and four items.

### Is a group of marks a small word?

Rule 13: a group of two or three marks written together is a word that the manuscript has elsewhere, in **9 of 11** groups (`od` 8 times, `lg` 1 time, `sy` 37 times, `ar` 401 times, `dol` 109 times, `ok` 8 times, `lo` 20 times; not `fo`, `vr`). Control: the same marks dealt among the places in groups give 5.89; the same or more in 1.8% (set transcription 8 of 9, 2.9%). The first marks are `o` (3 times), `s`, `l` (2 times), `f`, `a`, `v`, `d`; the last `d`, `o`, `y`, `r` (2 each), `g`, `l`, `k`.

It holds weakly: some of those "words" are rare (`od`, `ok` with eight occurrences, `lg` once) and 2 to 3% for one rule of thirty-two is not a finding. It says only that the order inside the group is not arbitrary: in front stands rather a sign from the beginning of a word, at the back from the end.

### Which words get marks?

The words after marks (20) against the other words of the first and third ring (33). Control: 20 of 53 words selected randomly; and random words of the manuscript of the same length.

| no. | what | after marks | others | random selection | random words of the manuscript |
|---|---|---|---|---|---|
| 17 | the word has no beginning | 8 of 20 | 9 of 33 | 6.40 (25%) | 8.64 (72%) |
| 18 | the word is nowhere else in the manuscript | 9 of 20 | 10 of 33 | 7.18 (21%) | 3.60 (0.2%) |
| 19 | the word is elsewhere fewer than five times | 12 of 20 | 14 of 33 | 9.83 (17%) | 6.27 (0.4%) |
| 20 | the word does not fit the pattern front piece + `e` + back piece | 8 of 20 | 11 of 33 | 7.15 (42%) | 6.77 (34%) |
| 21 | the word starts with `r`, `l`, `e`, `k`, `t` | 4 of 20 | 2 of 33 | 2.26 (13%) | 2.24 (19%) |
| 22 | average number of signs | **4.85** | 3.73 | as long in **0.10%** | |

- **The marks stand before long words.** The difference 4.85 against 3.73 signs comes out with a random selection in 10 cases of 10,000. With the division of words by the transcription (an uncertain space is not counted as a space) 5.20 against 4.35 for all words, by chance in 0.32%. It is the only number that holds even after dividing by the number of rules tried.
- **Elsewhere it is the other way round.** In ordinary text the word after a free sign is shorter than the word after a word (3.80 against 4.43 signs), in circular and ray texts of other pages also (4.23 against 4.66). In the fourth ring of f57v short words (`aiin`, `ar`, `dar`) stand after the runs of signs and the long ones are separate (`teodar`, `otodal`, `sheky`, `oteeody`); the rule does not hold there, but those are three words.
- **Rarity is a matter of the page, not of the marks.** Words that are nowhere else are 9 of 20 after marks and 10 of 33 among the others; random words of the manuscript of the same length would have 3.6 of them. So whole rings are full of words written once, whether marks stand before them or not.
- Words without a beginning and words with an unusual first sign are somewhat more frequent after marks, but not above chance. The impression "the word lacks a piece at the front" was thus not supported by the counts.

### Are they ordinary free signs?

Rule 29, the stock. In paragraph text there are 1,138 free single signs: `s` 27%, `y` 23%, `l` 14%, `o` 13%, `r` 12%, `d` 4%; those six make 93%.

| where | signs | of the six common free ones | in the row of seventeen | of those in the first seven places of the row (`o l d r v x k`) |
|---|---|---|---|---|
| marks of the first and third ring | 32 | 62% | 75% | 83% |
| single signs of the fourth ring | 28 | 61% | 82% | 70% |
| the row of seventeen | 17 | 35% | 100% | 47% |
| the column on f66r | 33 | 52% | 73% | 58% |

The marks at words are not selected evenly from the row of seventeen: they take mainly from its beginning, where ordinary letters stand (`o` 6 times, `v`, `d`, `l` 3 times), and add `y`, `s` (3 each), which are also common free signs. Outside the row are `s`, `g`, `sh`, `a`, `ch`, `f`. The rare signs of the row (`@169`, `@170`, `@171`) never stand at words, `@172` once.

Rule 30, behaviour. Free single signs inside a line, between two words; control: the signs dealt anew among their places within the hand.

| | paragraph text (772 signs) | circles and rays of other pages (73) | f57v, scan | f57v, transcription | f66r |
|---|---|---|---|---|---|
| the word before the sign ends with it | 5.2% (dealt 13.1%) | 5.5% (15.5%) | 3 of 19 | 3 of 14 | 4 of 15 |
| the word after the sign starts with it | 3.1% (3.4%) | 4.1% (7.2%) | 0 of 20 | 0 of 15 | (there is no word after the sign there) |
| the sign + the word after it is a word of the manuscript | **58.3%** (44.8%) | 49.3% (38.9%) | 3 of 20 | 2 of 15 | (the same) |
| the word before + the sign is a word of the manuscript | 24.9% (16.5%) | 43.8% (26.8%) | 1 of 19 | 0 of 14 | 1 of 15 |

(For f57v the last mark of the group is taken; for the line "the word before + the sign" the first. On f66r the word stands only before the sign; a sign written before that word gives a known word 2 times of 15.)

- **An ordinary free sign is a piece of the neighbouring word.** In 58% of cases it gives with the word after it a word that the manuscript knows, in a quarter of cases with the word before it. So it comes out for all three hands and in circular texts of other pages.
- **The marks on f57v and the signs on f66r are not like that.** On f57v a mark gives with the word after it a known word 3 times of 20 (in the set transcription 2 times of 15), on f66r a word with the sign after it once of 15. Partly this is made by the stock (`v`, `x`, `k`, `f` cannot be glued to a word), but even with it the control (b) comes out equally low. So they are not chipped-off beginnings of words; they stand on their own.

### Two rings, two versions?

Control: the second ring turned by 15° to 345° (331 turns).

| no. | what | 1st and 3rd | 1st and 4th | 3rd and 4th |
|---|---|---|---|---|
| 24 | similarity of a word with the most similar word of the second ring above it | 0.338 (turned 0.265; as high in 7%) | 0.277 (0.310; 67%) | 0.296 (0.290; 47%) |
| 25 | single signs that have within 8° the same sign in the second ring | 3 (turned 0.67; 6.6%) | 2 (1.95; 66%) | 1 (0.87; 55%) |

Between the first and the third ring there is something, but weak: 7% for both measures, and both stand on the same places (`o d`, `s y`, `rkedam` / `dkedar` with a similarity of 0.67, `daiir` / `chedaiin` 0.50). I looked for it after I had seen it on the bands. The fourth ring is unrelated to the others altogether.

### The fourth ring

- **Rule 26, the row read with a step:** the places of its signs in the row are 1 5 2 4 8 3 13 16 15 2 7 6 2 4 14 1 4 11 2 3 15 6 2. The most frequent step is 4 places, 4 times of 22; with the order shuffled 3.67 (53%). It is not a step.
- **Rule 27, marks of another ring without words:** the longest common subsequence with the marks of the third ring is 7 of 11 (shuffled 5.45; as long in 10%), with the marks of the first 9 of 21 (8.72; 57%). So `s y … k x` in the same order means nothing in itself.
- **Rule 28, common pairs of neighbouring signs** with the first and third ring: one (`s y`); shuffled 1.51.

The fourth ring is something other than the items: long runs of signs from the same stock, without the order of the row and without a link to the other rings.

## f66r

Fifteen words, each with a sign next to it (read from the left, the word stands before the sign). Control: words dealt anew among the places.

| rule (number on f57v) | f66r | dealt | the same or more |
|---|---|---|---|
| the word ends with the sign next to it (9) | 4 of 15 | 1.67 | 3.3% |
| the word starts with the sign (1) | 1 of 15 | 1.06 | 68% |
| the word contains the sign (4) | 5 of 15 | 3.54 | 24% |
| sign + word is a word of the manuscript (5) | 2 of 15 | 1.14 | 31% |
| word + sign is a word of the manuscript (11) | 1 of 15 | 0.67 | 56% |
| the word ends with the sign next to it or the sign under it | 5 of 15 | 2.19 | 2.1% |
| the word is nowhere else in the manuscript | 5 of 15 | random words of the same length 1.59 | 1.5% |
| the word has no beginning | 3 of 15 | random words 6.91 | 99.6% (so less than by chance) |

What carried over:

- **Carried over:** the mark repeats the end of the word before it (f66r 4 of 15, f57v 3 of 14). The mark cannot be glued to the word (f57v 2 to 3 of 15 to 20, f66r 1 to 2 of 15). The words at marks are unusually often words written once (f66r 5 of 15, on f57v 9 of 20, but there it holds for whole rings).
- **Did not carry over:** the words on f66r almost all have a beginning (12 of 15), on f57v eight words of twenty lack it. The length of words cannot be compared, on f66r there are no "other words" of the same column.

## What I read from this

Against the forms that were on offer:

- **A key "mark → value" or a table of abbreviations.** I would expect the same mark to give the same word or at least the same piece of a word. The same group returns twice and the words are different; the same single mark does not give the same word edge even once of eighteen. Not supported.
- **Coordinates in a 17 × 17 table.** The marks at words are not distributed evenly of the seventeen (83% from the first seven places and a quarter outside the row), so only a corner of the table would be used. With twenty items nothing more can be said.
- **Names with initials.** The word starts with the first mark twice of twenty. No.
- **A broken-off beginning of a word** (like free signs elsewhere). No: it does not glue to the word.
- **Worked examples "word, setting, result".** The word after the marks is not more similar to the word before them than to other neighbours. Not supported; but if the setting changed the word beyond recognition, this test does not see it.
- **A list of marks at the words they belong to** (a syllabary, a model word for a mark). That is the reading that remains after counting, only the other way round than how the page is read at first sight: the mark goes not with the word **after** it, but with the word **before** it, and repeats its end. On f66r it is built so into columns.

So by the items the page does not look like a table by which a word is obtained from marks. It looks like text into which one to three signs are inserted before long words, which are unrelated measurably to the word after them and weakly to the word before them (they repeat its end). Whether it is instructions, they are instructions written in a way that I cannot recognize from twenty items. RemoteFox's conjecture about the wheel with a permutation this neither supports nor refutes: the tests looked only at what is visible on the signs.

## What stands out and what does not

What stands out (ordered by how much it bears):

1. **The marks stand before long words**: 4.85 against 3.73 signs, by chance in 0.10% (division by the transcription 0.32%). In ordinary text and in other circles the word after a free sign is on the contrary shorter.
2. **The marks are not ordinary free signs**: with the word after them they give a known word 3 times of 20, an ordinary free sign in 58% of cases.
3. **A group of marks ends like the word before it**: f57v 3 of 14, f66r 4 of 15, together 7 of 29 (by chance in 0.32%; with the set by the scan 1.8%). The only thing that came out on both pages.

Weak, on the edge:

- a group of marks is itself a small word (9 of 11, by chance in 1.8%);
- the first and third ring have at the same angle similar words and the same marks (both 7%).

Did not come out (the same as the control or below it): the word starts, ends, contains the marks; marks with the word together, backwards, as a wrapper; the number of marks and the length of the word; the same mark → the same word edge; the same group → a similar word; the word before and the word after the marks are similar; the word after the marks has no beginning, does not fit the pattern, starts with an unusual sign; the fourth ring as a row with a step or as marks of other rings.

How much was tried: 32 numbered rules, with both sets, two controls and places outside f57v over a hundred comparisons. With so many comparisons several numbers come out below 5% by themselves. As a finding I take only point 1 (it bears division by the number of rules) and with a caveat point 3 (two places, the direction given in advance from f66r). Everything else is an observation.

## What I would look at on the scan

1. **`defo [f][o]`.** The gap between `f` and `o` is 0.3°, so it can be the word `fo`. Then it is `defo fo`, a repeated word ending, and not two marks. The same `yty [s][y]` and `okal [d][o][l]`: are the last sign of the word and the last mark one shape written the same?
2. **`sal,y`.** If `y` belongs to `sal` (`saly`), it is not a mark before `soeos` and there is one item fewer. Similarly `l,g` before `sos` (is `g` really the `g` that elsewhere stands only at the end of a word?), `v,r` before `okeey` and `s,aiin`.
3. **`rkedam` and `dkedar` above each other** (44° to 64°): is the first sign of `rkedam` really `r` and which of the two shapes of `r` that the row of seventeen distinguishes? If it were `d`, almost the same word stands above each other.
4. **Uncertain readings in the transcription:** `dkal[s:r]` in the first ring, three times `[s:r]` and `[v:a]`, `[a:?]` in the fourth, `[d:j]` in the row. `s` and `a` are signs outside the row of seventeen; if it were `r`, the marks of the fourth ring are almost all from the row.
5. **f66r:** three words stand on the edge between two signs (`saiin`, `qolsa`, `raral`). And the opposite direction: does the word stand at the sign, or the sign at the word, that is what was written first?
6. **More items.** Twenty is little for anything finer. Other places where a word stands next to a single sign are f49v (a mark before a line; there one could try whether the mark repeats the end of the **previous** line) and the six single signs between the points of the star on f69r.

## What I am not sure about

- **Selecting the rule after looking.** I chose rule 9 with the items before my eyes; independent of that is only f66r, where it was computed earlier.
- **The division into pieces.** The set by the scan has five items that the transcription does not separate and three tight places (`f`·`o`, `s`·`aiin`, `l` after `soefchees`). I give the results for both sets; where they differ (rule 9: 4% against 18%), the weaker holds.
- **The length of words** is counted in signs of the transcription (`ch`, `sh` and a run of `i` is one sign). Pieces that arise by dividing an uncertain space (`dy`, `das`, `oty`) shorten the "other words"; that is why there is also the count with the division by the transcription next to it.
- **Words with a rare sign** are discarded by the reader of the rest of the manuscript, so "the word is elsewhere" is underestimated for them. On f57v this concerns only marks, not the words of the items.
- **Control (b)** draws words from the whole manuscript, not from circular texts of the same hand; the words of the rings of f57v are rarer and shorter than average, so for rules 17 to 21 I give mainly the comparison with the other words of the same rings.
