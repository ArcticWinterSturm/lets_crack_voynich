# Line end: `m`, words in `-ly` and `-ry`, and hand 1

*5 Oct 2026. Four things left over after the loss test (FAKTA A30): a corpus layer for `m` at the line end, what the words in `-ly` and `-ry` are, why for hand 1 the families of shapes decrease at the line end, and a correction of the line-end rule following the [review](recenze_2026-10-05_a.md). Scripts `scripts/archive/analysis/line_end_m.py`, `scripts/archive/analysis/line_end_y.py`, `scripts/archive/analysis/line_end_hand1.py`, `scripts/archive/analysis/line_unit.py end`, layer in `scripts/corpus.py`.*

> !! **Corrected after an independent review ([review](recenze_2026-10-06_b.md), finding 6).** The main conclusion stands: a swap of `m` for `r` or `l` does not follow from the weights and is not excluded. Two things in section 1 do not hold. The check "planted swap" tests nothing: the measure adds up for each stem the shapes in `-r`, `-l` and `-m` together, so a swap does not change that sum and the number 47 ± 11 is the same shuffled text as 48 ± 12. And the sentence "hands 2 and 3 look like text where other words stand at the line end" has no support: families that have nothing to do with `m` are just as unequal at the line end (7.3 to 8.9 per stem against 10.3 for the family `-r`, `-l`, `-m`). For hands 2 and 3 the numbers do not contradict a swap any more than anything else. The correction is in section 1 under the table; the check with a planted `y` in section 4 has, according to the output, the same construction and most likely the same flaw, but this has not been verified.

## In brief

- **That `m` at the line end stands in place of `r` or `l` does not follow from the weights.** The sum of shapes in `-r`, `-l`, `-m` is the same at the line end as inside only in total and only for ordinary stems. Stem by stem it does not hold: words in `-ol` and `-or` are at the line end a half to a third, words in `-al`, `-ar`, `-am` twice as many. The equality in A30 is an interplay of the loss of some and the surplus of others.
- **Which of `r` and `l` `m` would replace cannot be guessed.** The hidden last sign of words inside lines I guess from the family of the stem in 58% of cases; whoever always says `r` hits 56%.
- **The layer `ends` therefore only marks the word.** Of 621 last words in `-m` it marks 381 and the sign decides for 15. On the vocabulary almost nothing changes (4 words of 4,953).
- **Words in `-ly` and `-ry` stand where writing ends, whatever the reason:** at the right margin (71 words per thousand), at the end of a paragraph (63) and before a drawing that interrupts the line (52); elsewhere 8. Words in `-m` stand mainly at the margin (172), at the end of a paragraph half as many (89) and before a drawing only 27.
- **They are whole words that the manuscript writes elsewhere too, only rarely.** `oly` stands at the line end 39 times and elsewhere 17 times, `daly` 13 times and 13 times. They are related neither to line length nor to the word before them.
- **For hand 1 the family decreases because it is made of words in `-ol` and `-or`** (83% of the family inside a line). These avoid the line end for all hands; hands 2 and 3 have fewer of them and their loss is compensated by words in `-al`, `-ar`, `-am`.
- **The line-end rule after the correction:** false hits are 4.7% (earlier 3.5%), hits on the last word 17.7% (earlier 15.7%). A check that learns the ends anew finds them already with a change in 1.5% of lines.

## What I ask

At the line end there stand more often words that end in `m` (`am`, `dam`, `okam`) and words that end in `y` after `l` or `r` (`oly`, `ary`, `daly`). The test of the morning of 5 Oct ([write-up](../archiv/EXPERIMENTY_do_2026-10-29.md#pridava-se-na-konci-radku-znak-nebo-tam-stoji-jina-slova)) said: words of the family `okar`, `okal`, `okam` are at the line end as frequent as inside (270 and 275 per thousand words), only that `-m` rises in it from 6 to 114. From this it was read that the scribe at the line end writes `m` instead of `r` or `l`. For `y` the weight did not fit, so words in `-ly` and `-ry` "stand in addition" there.

Four questions remained:

1. Can `m` be restored to `r` or `l` by a corpus layer? And can it be told to which of them?
2. What are the words in `-ly` and `-ry`, if not `ol` with an added `y`?
3. Why for hand 1 do the families decrease at the line end (232 against 320)?
4. The review criticised the line-end rule in `line_unit.py` for a wrong reference of false hits and for a check that learns nothing.

The order below is different, because the answer to the first question begins with whether a swap holds at all.

## 1. Does `m` stand in place of `r` or `l`?

### How I measured

If at the line end only the last sign changes, then as many words in `-ar` and `-al` must be lost as words in `-am` are gained, and the same separately for `-or`, `-ol`, `-om`. And that must hold for every stem: `okar` and `okal` together with `okam` must weigh at the line end the same as inside, and likewise `dar`, `dal`, `dam` or `chor`, `chol`, `chom`.

I counted words per thousand words at the last place of a line and inside, in the cleaned corpus with merged variants, on lines of at least six words that do not begin a paragraph (as in A30). The deviation is against words shuffled inside the line, a hundred times.

### By word ending

| word ending | last word | second to last | inside | deviation of the last |
|---|---|---|---|---|
| `-ar` | 52 | 87 | 68 | −3.3 |
| `-al` | 65 | 58 | 52 | +3.3 |
| `-am` | 135 | 14 | 5 | +49.7 |
| `-or` | 31 | 49 | 62 | −7.4 |
| `-ol` | 45 | 86 | 105 | −10.0 |
| `-om` | 25 | 2 | 2 | +15.9 |
| `a` and `r`, `l` or `m` | 252 | 158 | 125 | +20.1 |
| `o` and `r`, `l` or `m` | 101 | 137 | 169 | −9.6 |
| any `r`, `l`, `m` | 382 | 329 | 327 | +6.3 |

- **Words in `-am` increase by 130 per thousand, words in `-ar` decrease by 16 and words in `-al` increase by 12.** Words in `-am` thus have nowhere to come from by a swap.
- **For `o` it is the other way round:** `-ol` and `-or` lose 92 per thousand and `-om` gains 23.
- **By hands:** for hands 2 and 3 `-ar` decreases by 33 (79 → 46 and 84 → 51), `-al` stays, `-am` increases by 119 and 200. For hand 1 at the line end `-ar` (33 → 60) and `-al` (23 → 63) increase too.

The table counts all words. A30 counted only the families of ordinary stems (a shape in `-r` or `-l` inside lines at least five times); that is why 270 against 275 came out there and 382 against 327 here. The difference is made by words like `ram`, `oram`, `alam`, `olkam`, which have no ordinary shape in `-r` or `-l`.

### By stem

| stem | shapes | at the line end per thousand | before the end per thousand | at the end there are / would be expected |
|---|---|---|---|---|
| `o` | `or`, `ol`, `om` | 19.5 | 36.7 | 49 / 92 |
| `cho` | `chor`, `chol`, `chom` | 3.2 | 30.2 | 8 / 76 |
| `cheo` | `cheor`, `cheol`, `cheom` | 6.4 | 14.8 | 16 / 37 |
| `a` | `ar`, `al`, `am` | 33.4 | 18.7 | 84 / 47 |
| `da` | `dar`, `dal`, `dam` | 38.2 | 14.6 | 96 / 37 |
| `oka` | `okar`, `okal`, `okam` | 24.3 | 19.3 | 61 / 48 |
| `qoka` | `qokar`, `qokal`, `qokam` | 16.3 | 15.9 | 41 / 40 |

The family `chor`, `chol`, `chom` has at the line end a tenth of its weight, the family `dar`, `dal`, `dam` two and a half times. For `da` also `dar` alone is more frequent at the line end (13.9 against 8.1) and `dal` (11.5 against 5.7). Only `qoka` and roughly `oka` fit.

In one number: the sum of squares of the deviations of families from their weight before the line end (chi-square over the stems that are expected at the end at least three times).

| text | all hands | hand 1 | hand 2 | hand 3 |
|---|---|---|---|---|
| manuscript | 401 | 278 | 45 | 73 |
| words shuffled inside the line | 48 ± 12 | 23 ± 7 | 19 ± 6 | 16 ± 7 |
| shuffled text with a planted swap (`r`, `l` → `m` for 37 to 54% of last words) | 47 ± 11 | 23 ± 7 | 19 ± 7 | 15 ± 6 |
| shuffled text with planted other words (12 to 24% of last words replaced by an actual last word in `-m`) | 157 ± 33 | 48 ± 16 | 62 ± 24 | 43 ± 15 |

- **The planted swap** leaves the number where it is for shuffled text. But this is not a result, it follows from the construction: the measure adds up for each stem the shapes in `-r`, `-l` and `-m` together and a swap of `r` or `l` for `m` does not change that sum. The row "planted swap" is the same shuffled text computed a second time and as a check says nothing.
- **The manuscript** is from the planted swap, that is, from shuffled text, 32.8 deviations (hand 1: 34.3, hand 2: 3.7, hand 3: 9.3). The families thus do not hold their weight by stems. But this is not a peculiarity of families with `m`; see the baseline below.
- **From the planted other words** the manuscript is for hand 2 by −0.7 deviations and for hand 3 by +2.0. On 5 Oct I wrote from this that hands 2 and 3 look like text where other words stand at the line end. That does not hold: both checks are planted into shuffled text, which has no other habit at the line end, whereas the manuscript has many. For hands 2 and 3 the inequality by stems (45 and 73) is within what families without `m` also have at the line end; between a swap and other words the numbers do not decide here. Hand 1 fits neither (14.1 deviations from the planted other words) and is the only one that has families with `m` above the baseline; moreover words in `-ol` and `-or` disappear for it (section 5).

**Baseline (review recomputation).** The same measure, the same lines, other families; in brackets the inequality per stem.

| family | all hands | hand 1 | hand 2 | hand 3 |
|---|---|---|---|---|
| `-r`, `-l`, `-m` (as above) | 401 over 39 stems (10.3) | 278 over 20 (13.9) | 45 over 15 (3.0) | 73 over 15 (4.9) |
| words in `-y`, stem without `y` | 491 over 55 (8.9) | 179 over 20 (8.9) | 186 over 27 (6.9) | 59 over 17 (3.5) |
| words in `-y`, `-n`, `-s`, `-d` | 604 over 76 (8.0) | 238 over 27 (8.8) | 216 over 35 (6.2) | 124 over 29 (4.3) |
| whole words that do not end in `r`, `l`, `m` | 622 over 85 (7.3) | 237 over 30 (7.9) | 210 over 37 (5.7) | 111 over 29 (3.8) |

- **At the line end the weights of families move for all kinds of words roughly equally,** seven to ten times more than in shuffled text. The inequality 401 is a general property of the line end, not a peculiarity of families with `m`.
- **For hand 2 the families `-r`, `-l`, `-m` hold their weight better than families that have nothing in common with `m`** (3.0 against 5.7 to 6.9 per stem), for hand 3 likewise (4.9 against 3.5 to 4.3). Text with a real swap and with ordinary line-end habits would come out the same for these hands.
- **Only for hand 1 are the families with `m` above the others** (13.9 against 7.9 to 8.9), and that because of four stems in `a` (174 of 278).

### What follows

> !! The sentence from A30 "`m` at the line end stands in place of `r` or `l`" does not follow from the weights. A weaker one holds: words in `-m` are twenty times more frequent at the line end than inside and for ordinary stems the family `-r`, `-l`, `-m` weighs the same in total. That equality is the sum of two opposite shifts, not a preservation by stems.

It does not exclude a swap. If the line end attracted words in `a` with `r` or `l` as such (for hand 1 there really are twice as many there) and the scribe wrote some of them with `m`, the same numbers would come out. The weights do not decide between these two readings, because we do not know how many words in `-ar` and `-al` would stand at the line end without `m`.

## 2. Can it be guessed whether `m` stands for `r` or for `l`?

For words inside lines (without the last two) I hid the last sign of all words in `-r` and `-l` and guessed it from the other words. There are 8,389 of them (4,096 in `-r`, 4,293 in `-l`). The second column weights the words so that stems are represented as for the last words in `-m` (a lot of `a`, `da`, `ota`, `oka`); that is the accuracy that matters for the layer. One deviation of the share is 0.5 points and in the weighted column 1.3 points.

| what I guess from | correct | weighted by stems of the final `m` |
|---|---|---|
| always the more frequent sign (`l`) | 51.2% | 44.3% |
| always `r` | 48.8% | 55.7% |
| the hand's more frequent sign | 52.7% | 49.5% |
| the more frequent sign on the page | 58.9% | 57.0% |
| family of the stem (is `okar` more frequent than `okal`?) | 61.9% | 58.4% |
| family of the stem on the page | 61.7% | 58.2% |
| sum: stem, page, last sign of the word before it | 63.8% | 60.2% |

The best guess is 4 to 5 points above someone who always says the same. A stem carries `r` and `l` nearly equally often (`dar` 207 times and `dal` 135 times, `okar` 109 times and `okal` 99 times), so the sign is not a matter of the stem.

Certainty can be bought only at the price of coverage:

| the family decides when the more frequent shape is at least five times and | decides words | of them correct |
|---|---|---|
| twice more frequent than the other | 19.6% | 70.9% |
| five times | 6.9% | 87.1% |
| ten times | 3.9% | 93.1% |

The test does not say what `m` at the line end really is; there I do not know the answer. It says only that from the stem and surroundings `r` cannot be told from `l`.

## 3. The layer `ends` in the corpus

`scripts/corpus.py` has a new layer `ends`. The last word of a line of paragraph text that ends in `m` it marks when its shapes in `-r` and `-l` together stand before the last two words of lines at least five times and at least ten times more often than the word itself. The layer of the extra sign at the line start has the same thresholds.

**How it is written, what it does not know.** The column `end` carries a mark:

- `m>r` or `m>l` when one shape is at least ten times more frequent than the other. Only then does the layer change the word (column `restored`, `daim` → `dair`).
- `m>rl` or `m>lr` when the family does not decide; the first is the more frequent shape. The word stays as written, with `m`. `okam` has the mark `m>rl`, because `okar` stands 109 times and `okal` 99 times.
- `-` when the word is not marked.

**How many.**

| | last word of the line | second to last word (check) |
|---|---|---|
| words | 3,915 | 3,965 |
| end in `m` | 621 (15.9%) | 72 (1.8%) |
| marked | 381 (9.7% of words, 61% of words in `-m`) | 55 (1.4% of words, 76% of words in `-m`) |
| decided | 15 | 2 |

A word in `-m` that is one sign away from an ordinary word is as often at the line end as before it (61 and 76%). The mark thus does not say "this word was changed", only "this word ends the line, ends in `m` and has ordinary siblings". Marked words: `am` 57 times, `dam` 54 times, `otam` 28 times, `qokam` 21 times, `okam` 20 times. Unmarked words in `-m` number 240 (176 different): `alam`, `olkam`, `ytam`, `aram`, `daram`; more than half of them (55%) the careful cut divides into two words (`al am`, `ol kam`), of the marked ones 19%.

Examples of lines:

| locus | hand | line | mark |
|---|---|---|---|
| f1v.1 | 1 | `kchsy chydaiin ol o l tchey char cfhar am` | `m>rl` |
| f3r.2 | 1 | `ycheor chor dam qotcham cham` | `m>rl` |
| f6v.8 | 1 | `ychor chor okchey qokom` | `m>lr` |
| f9v.7 | 1 | `qo chol chol daiin otal dor daim` | `m>r` |

**Why its own columns.** The corpus test guards that the layers of a word only omit or split. A swap of a sign does not belong into that contract, so the layer has its own columns (`end`, `restored`, `careful_restored`, `loose_restored`) and the other layers do not know about it. I did not soften the test, I added three new ones: the swap may change only the last `m` of the last word of a line to one of two signs; without the layer the text is word for word the same as before; only a one-sided family decides.

**What the layer would change in four corpora.** The first 20,000 words of paragraphs B, variants merged; the layer is not added to the corpora in `scripts/metrics.py`.

| corpus | different words, of them once | with the layer | if each marked word were read as the more frequent shape |
|---|---|---|---|
| as written | 3,290, 64.8% | 3,287, 64.8% | 3,268, 65.2% |
| cleaned | 3,058, 64.9% | 3,055, 65.0% | 3,036, 65.3% |
| carefully split | 1,708, 62.7% | 1,706, 62.7% | 1,698, 62.8% |
| freely split | 1,317, 52.8% | 1,316, 52.9% | 1,313, 53.0% |

The layer removes two to three words of the vocabulary. Even if all 264 marked words were read as the more frequent shape, 22 words of 3,058 would be lost and the share of words written once would not move. The surplus of words written once at the line end (A29) this layer does not explain.

## 4. What the words in `-ly` and `-ry` are

Paragraph text, words as transcribed, without extra signs at the line start; 3,915 lines of at least two words.

### Which words

At the line end there are 274 of them (152 in `-ly`, 122 in `-ry`), 118 different. Counts: at the line end / before a drawing / elsewhere.

| word | counts | word | counts |
|---|---|---|---|
| `oly` | 39 / 7 / 10 | `ary` | 16 / 1 / 1 |
| `daly` | 13 / 1 / 12 | `dary` | 11 / 1 / 4 |
| `aly` | 9 / 0 / 9 | `ry` | 9 / 0 / 2 |
| `ly` | 8 / 2 / 2 | `ory` | 9 / 0 / 6 |
| `okaly` | 6 / 1 / 9 | `chory` | 7 / 2 / 2 |
| `qokaly` | 3 / 3 / 11 | `okary` | 5 / 0 / 2 |

- **They are words that the manuscript knows elsewhere too.** 69% of them stand also outside the line end; `oly` is at the line end 10.0 times per thousand words and elsewhere 0.35 times, `daly` 3.3 and 0.42, `qokaly` 0.8 and 0.39.
- **Written once are 27%,** for other last words 20.5%. Against the same words shuffled inside the line this is not more (−1.5 deviations): words in `-ly` and `-ry` are rarer everywhere, not especially at the line end.

Examples: f3v.1 (hand 1) `koaiin cphor qotoy sha ckhol ykoaiin s oly`; f6r.9 `dar sheol skaiiodar otaiin chory`; before a drawing f4v.2 `ol chey chy cthy shkchor sheo cheory / choldy` and f9r.1 `tydlo choly cthor orchey s shy odaiin sary / shor cthy`; at the end of a paragraph f20v.11 `okoiin chey chory`.

### Where

Per thousand words, last word of the line / words before it; in brackets the deviation against shuffling inside the line.

| | `-ly`, `-ry` | `-m` |
|---|---|---|
| hand 1 | 46 / 11 (+11.0) | 105 / 16 (+19.5) |
| hand 2 | 97 / 8 (+20.3) | 138 / 5 (+31.7) |
| hand 3 | 70 / 10 (+14.6) | 239 / 7 (+44.9) |
| hands 4 and 5 | 56 / 10 and 91 / 22 | 178 / 15 and 205 / 8 |
| herbal | 45 / 11 | 130 / 15 |
| baths | 125 / 7 | 79 / 0.2 |
| recipes | 69 / 10 | 239 / 8 |
| language A | 50 / 16 | 115 / 17 |
| language B | 83 / 7 | 184 / 5 |

They are in all hands, on all kinds of pages and in both languages. Hand 2 has the most of them on the pages of the baths, hand 1 the fewest.

### Three places where writing ends

A line ends at the right margin, or earlier, because a paragraph ends or a drawing interrupts it and the text continues after it. Lines that end a paragraph have on average 0.64 of the length of a regular line of their page and 85% of them are shorter than 0.85; there the scribe did not run out of space.

| per thousand words | at the margin | end of paragraph | before a drawing | elsewhere |
|---|---|---|---|---|
| places | 3,042 | 650 | 629 | 26,901 |
| `-ly`, `-ry` | 71 (+23.5) | 63 (+8.9) | 52 (+10.8) | 8 |
| `-m` | 172 (+52.9) | 89 (+13.6) | 27 (+3.2) | 8.5 |

- **Words in `-ly` and `-ry` stand at all three places almost equally often,** six to eight times more often than elsewhere.
- **Words in `-m` belong mainly to the margin.** At the end of a paragraph there are half as many, before a drawing a sixth (three times the ordinary place).
- **By hands it is not uniform.** For hand 2 `-ly`, `-ry` before a drawing are as frequent as at the margin (99 and 107), but at the end of a paragraph only 32 (5 words of 154 places). For hands 1 and 3 they are more frequent at the end of a paragraph than at the margin (57 and 45, 84 and 66). For hand 3 there are only 22 drawings in a line, nothing can be said there.

### Line length

Line length in signs (with spaces) divided by the median of the lines of the page; only lines at the margin that a drawing does not interrupt. Null: the kind of the last word dealt anew among lines of the same page.

| last word | lines | whole line | line without the last word | signs of the last word |
|---|---|---|---|---|
| `-ly`, `-ry` | 199 | 0.99 (−1.2) | 0.87 (−1.5) | 4.2 |
| `-m` | 467 | 1.00 (+1.2) | 0.90 (+0.9) | 4.3 |
| other | 2,012 | 1.01 | 0.88 | 4.1 |

Lines with a word in `-ly` or `-ry` are neither shorter nor fuller than the others. One deviation of the null is 0.011, so a difference of 3 to 4% of line length (roughly one and a half signs) the test would see. A word that fills the remaining space, or a word shortened because space ran out, would not look like this; a smaller difference the test does not see.

### The word before them and the line after them

- **The word before them:** the last sign of the preceding word for `-ly`, `-ry` does not differ from other lines (chi-square 8.3, after dealing the last words anew 7.8 ± 4.1). Check: when I planted `ol` before the last word in a fifth of those lines, +11.2 deviations came out. Pairs like `ol oly` are four, chance gives 2.0 ± 1.2.
- **For `-m` a weak tie there is** (+4.4 deviations): before a word in `-m` there stand more often `ar` (2.6 against 1.0%), `al` (1.3 against 0.5%) and `aiin`. That is the known colour of the place, neighbours share a word ending.
- **The next line** begins with `y` after a line with `-ly`, `-ry` in 14.9 ± 2.2% of cases, after others in 14.7 ± 0.7%. The extra sign at the start of the next line is thus not the same `y` from the line end. A difference under six points would not be visible.

### Is `y` added to a word in `-l` or `-r`?

The same test as for `m`, the families are a word in `-l` or `-r` and the same with `y`.

| per thousand words | last | inside | deviation |
|---|---|---|---|
| `-al`, `-ar`, `-ol`, `-or` | 192 | 288 | −11.5 |
| the same with `y` | 56 | 7 | +19.5 |
| both | 248 | 295 | −5.8 |

| chi-square over stems | all hands | hand 1 | hand 2 | hand 3 |
|---|---|---|---|---|
| manuscript | 224 | 169 | 62 | 35 |
| shuffled text with a planted `y` (14 to 30% of last words in `-l`, `-r`) | 50 ± 10 | 22 ± 7 | 18 ± 8 | 18 ± 6 |
| shuffled text with planted other words | 83 ± 18 | 25 ± 7 | 52 ± 17 | 26 ± 10 |

It comes out the same as for `m`: the manuscript is far from the planted addition of `y` (17.3 deviations; hand 2: 5.8, hand 3: 2.8) and for hands 2 and 3 close to the planted other words (0.6 and 0.9). The same reservation applies as for `m` (warning at the top and section 1): the check has the same construction, the family adds up the shape with `y` and without, so the planted `y` most likely does not move the number by construction, and both checks are planted into text without other line-end habits. The review did not verify this for `y`. From the closeness to "other words" nothing follows for hands 2 and 3. For hand 2, moreover, in total exactly as many shapes with `y` are added as ordinary ones are lost (282 against 279). A30 thus distinguished between `m` and `y` only by which of them it ascribed the same loss of words in `-l` and `-r` to; that loss is one and belongs mainly to words in `-ol` and `-or`.

### So what it is

This is certain: they are rare words that appear where the text ends (margin, end of paragraph, drawing), are unrelated to how much space was left or to the neighbours, and the most frequent of them (`oly`, `ary`, `ry`, `ly`) are short. What they mean does not follow from this. From words in `-m` they differ in that any interruption of the text is enough for them; words in `-m` want the right margin.

## 5. Why for hand 1 the families decrease at the line end

I split the families from A30 by the sign before the last `r`, `l`, `m`.

| hand | family in total, last / inside | stems in `a` (ratio, share of the family inside) | stems in `o` (ratio, share) |
|---|---|---|---|
| 1 | 232 / 320 (0.73) | 137 / 44 (3.10; 14%) | 88 / 267 (0.33; 83%) |
| 2 | 252 / 249 (1.01) | 154 / 119 (1.30; 48%) | 90 / 121 (0.74; 49%) |
| 3 | 229 / 222 (1.03) | 189 / 126 (1.50; 57%) | 32 / 75 (0.43; 34%) |

- **For all three hands words in `o` with `r`, `l` decrease at the line end and words in `a` increase.** Hands 2 and 3 have both roughly half and half, so it evens out in the sum. Hand 1 has the family 83% from words in `-ol` and `-or`.
- **A test by swapping the ratios:** words of hand 1 with the ratios of hand 2 would give 0.82, with the ratios of hand 3 even 0.58 (reality 0.73). Words of hands 2 and 3 with the ratios of hand 1 would on the contrary increase at the line end (1.67 and 1.95). The loss is thus made by the composition of the family, not by a special treatment of `m` by hand 1.

What it is not (hand 1, words in `-ol`, `-or`, last word against the words before it; ratio):

| lines of hand 1 | lines | ratio |
|---|---|---|
| all | 749 | 0.24 |
| herbal / pharmacy | 582 / 152 | 0.24 / 0.24 |
| interrupted by a drawing / not interrupted | 301 / 448 | 0.25 / 0.23 |
| 6 to 7 words / 8 to 9 / 10 and more | 310 / 270 / 169 | 0.28 / 0.21 / 0.21 |
| shorter than 0.85 of a page / full line | 58 / 265 | 0.23 / 0.24 |
| ends a paragraph / does not | 69 / 680 | 0.18 / 0.24 |

The kind of page, a drawing in the line or line length change nothing in it. Plant labels are not in it at all, only paragraph text is measured.

Language and hand: hand 3 on its pages of language A has the ratio 0.11 (68 lines, −2.9 deviations), on pages B 0.55. Hand 2 on the herbal 0.45, on the baths 0.94. The loss of words in `-ol` and `-or` is thus strongest in language A, for both hands that write it; the sample of hand 3 is small, however.

Which words: hand 1 ends lines with the words `daiin` (66 times, 39 would be expected), `dy` (41, 8 expected), `dar` (24 and 8), `dal` (17 and 5), `dam` (17 and 2). At the line end it lacks `chol` (0 times, 29 expected), `chor` (3 and 20), `shol` (0 and 13), `sho` (0 and 12), `ol` (1 and 12), `chey` (1 and 10). Words in `-ol`, `-or` that do not begin with `ch` or `sh` are also lacking (ratio 0.29), so it is not only a matter of the word beginning.

The whole picture of the line end for hand 1, per thousand words last / inside: `-ol`, `-or` 68 / 296; `-ey` 11 / 105; `-o` 15 / 68; on the contrary `-al`, `-ar` 124 / 55; `-am`, `-om` 120 / 12; `-dy` 123 / 56; `-aiin`, `-ain` 207 / 125. For hands 2 and 3 mainly `-edy` (109 / 216 and 77 / 130), `-ey` and `-aiin` decrease.

## 6. Correction of the line-end rule (`line_unit.py end`)

The review found three things; all three are corrected and the mode is recomputed. The old output is in `data/results/2026-10-05_line_unit_end/line_unit_end_run_first.txt`.

**Reference of false hits (finding 2.2).** The word frequency was computed differently for each tested place, so the second-to-last word was blocked by words from line ends. Now there is one reference for all places: words before the last three words of a line.

| cleaned corpus | last word, earlier → now | second to last (false), earlier → now | third from the end |
|---|---|---|---|
| removal of a sign | 7.6 → 7.5% | 1.4 → 1.6% | 1.5% |
| swap of a sign | 8.9 → 10.8% | 1.4 → 2.5% | 1.9% |
| adding an ending | 1.3 → 1.2% | 1.4 → 1.4% | 1.6% |
| all | 15.7 → 17.7% | 3.5 → 4.7% | |

Swaps are now `m` → `r` 196 and `m` → `l` 143 (earlier 146 and 115); mainly `dam` → `dar` was added, which the old reference blocked. The review estimated false hits at 4.4%; with a reference without all three tested places it is 4.7%.

**The ratio repeats the occurrence of ends (finding 2.1).** The output now states next to the hits also what they rest on: a marked end has 30.8% of last words, 8.6% of second-to-last and 7.5% of third from the end; per word with a marked end the removal hits in 24 / 19 / 21% and the swap in 35 / 28 / 26%. With ends learned on the other half of the lines the same comes out (removal 6.9 / 1.4 / 1.3%, swap 10.4 / 2.3 / 1.9%), so the selection of ends on the same lines does not inflate the numbers; what inflates them is that the rule may hit only a word with a marked end.

**A check that learns anew (finding 2.3).** From each line I removed the last word and shuffled the rest; such text has no habit at the end. On its last word I planted a habit in 5, 10, 20 and 40% of lines and the ends are learned anew from that text.

| planted habit | at how many changed lines the ends are learned | rule hits | returns the same word | for ordinary words |
|---|---|---|---|---|
| `y` added after `l`, `r` | already at 1.8% (`ry` 5.4 times, `ly` 2.4 times) | 69 to 74% | 69 to 74% | 92 to 98% |
| `r`, `l` swapped for `m` | already at 1.5% (`om`, `m`, `am`) | 65 to 70% | 33 to 41% | 49 to 54% |
| cut-off ending | the ends are learned, but different ones (`k`, `t`, `ch`) | 64 to 71% | 17 to 19% | 25% |

- **Removal of `y`** the rule finds and restores even with a sparse habit.
- **A swap** it finds, but returns the correct word only in half of the cases for ordinary words, because `okam` can be read as `okar` and as `okal` (section 2).
- **Shortening** the rule cannot restore: a shortened word fits several endings. In text where nothing is planted it hits in 1.3% of lines, that is, as on the real line end (1.2%). The sentence "shortening is not visible" thus holds only weakly: the rule would not see it.

The surplus of words written once at the line end (A29) is unchanged 17.3 against 7.1%; after the rule 16.3% (earlier 15.9%).

## What cannot be told from the data

- **Whether `m` replaces anything.** The weights neither confirm nor refute it until it is known how many words in `-ar` and `-al` would stand at the line end without `m`. A text where the same is written twice with a different line break would decide; I know of none in the manuscript.
- **What `m` replaces, if it did.** From the stem, hand, page or neighbour `r` cannot be told from `l` better than in 60% of cases.
- **What the words in `-ly` and `-ry` mean.** I know where they stand and what they are unrelated to.
- **Whether something is shortened at the line end.** The rule does not see it (check in section 6).
- **Why words in `-ol` and `-or` miss the line end.** Measured is only that they miss it, most in language A, and that it is unrelated to drawings or line length.
- **Places before a drawing for hand 3** (22 places) and **language A for hand 3** (68 lines) are small samples.

## Files

| what | script | output |
|---|---|---|
| weights by stems, guess of `r`/`l`, layer, vocabulary | `scripts/archive/analysis/line_end_m.py` | `data/results/2026-10-05_line_end_m/line_end_m_run.txt` |
| words in `-ly`, `-ry` | `scripts/archive/analysis/line_end_y.py` | `data/results/2026-10-05_line_end_y/line_end_y_run.txt` |
| hand 1 | `scripts/archive/analysis/line_end_hand1.py` | `data/results/2026-10-05_line_end_hand1/line_end_hand1_run.txt` |
| layer `ends` | `scripts/corpus.py` | `data/corpus/build_run.txt`, `data/corpus/tokens.tsv` |
| line-end rule | `scripts/archive/analysis/line_unit.py end` | `data/results/2026-10-05_line_unit_end/line_unit_end_run.txt` (and the same section in `data/results/2026-10-05_line_unit/line_unit_run.txt`); old `data/results/2026-10-05_line_unit_end/line_unit_end_run_first.txt` |
| tests of the layer | `tests/test_corpus.py` | 14 tests |
