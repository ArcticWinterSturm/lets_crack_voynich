# A row of marks: f57v, f49v, f66r

> !! **High priority.** Three pages have next to the text or in the drawing a row of single marks and take them from a common stock of shapes, including rare ones. The circle on f57v distinguishes two different shapes that the transcription writes both as `r`, and the column on f49v makes the same distinction. On f66r two rare signs of the circle stand right one after another in the same order as in the circle. It is a common alphabet of marks, a candidate for the scale of the aid. That the column on f49v goes in the order of the circle was [not confirmed after checking the shapes on the scans](../../remotefox_analyza_kola_pokusy.md#is-the-column-on-f49v-the-same-row-as-the-circle-on-f57v-and-the-column-on-f66r).

Status 3 Oct 2026. Scripts: `scripts/archive/analysis/column_f66r.py` (order against the circle, both pages), `scripts/archive/analysis/column_f49v.py` and `scripts/archive/analysis/margin_key.py` (what a mark says about its line). Outputs: `data/results/2026-10-02_column_f66r/column_f66r_run.txt`, `data/results/2026-10-02_column_f49v/column_f49v_run.txt`, `data/results/2026-10-02_margin_key/margin_key_run.txt`. The shapes of the signs on the scans are compared in `docs/pozorovani/cisla.md`; the questions that remained open there (`e` against the 16th place of the circle, the small arc, the digits 1 to 5, the positions of words on f66r, scales in the drawings) are decided on the scan of f49v at double resolution in `docs/pozorovani/skeny_dluhy.md`.

## Three places

**f57v, the circle.** In the second ring from the outside stand seventeen single signs, four times round in the same order:

```
o l d r v x k m p @169 t r @170 @171 y c @172
```

(`p` is written as `f` in one quarter; the numbers after the at sign are rare signs that the transcription cannot write with a letter.)

![f57v, circles; the second ring from the outside is a row of single signs](../../images/cisla/f57v_kruhy.jpg)

The same page as a drawing with a transcription into Latin letters. Every word stands in a ring and at the angle where it is on the scan; single signs are yellow, the row of seventeen is numbered 1 to 17 in every quarter, rare signs without a letter are written as a number in angle brackets (`scripts/f57v_drawing.py`, angles from `data/f57v_prstence.tsv`):

![f57v, drawing of the four rings with a transcription into Latin letters; single signs yellow, the row of seventeen numbered in every quarter](../../images/cisla/f57v_prepis.svg)

**f49v, the column before the lines.** Before each of the 26 lines stands one sign. Next to the second to sixth sign there are pale Arabic digits 1 to 5.

```
f o r y e ɔ | k s | p o 2 y e ɔ | @164 | p o 2 y e ɔ | d y e k y
```

![f49v, upper half of the column with the digits 1 to 5](../../images/cisla/f49v_sloupec_nahore.jpg)

**f66r, two columns left of the text.** A column of 34 single signs and left of it a column of 15 words.

```
signs: y o s sh y d o f @169 x air d sh y f f y o d s f c @172 x t o @195 l r t o x p d
words: rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral
```

![f66r, left margin: column of words, column of signs, text](../../images/cisla/f66r_sloupec.jpg)

## f49v against the circle: common shapes yes, order no

First I identified from the transcription four shapes of the column with shapes of the circle (`f` = `p`; `2` = `r`; `e` = `c`; small arc `ɔ` = the last sign of the circle `@172`). Then the five numbered signs `o r y e ɔ` come out at places 1, 4, 15, 16, 17 of the circle, exactly in its order, and against shuffling it is 7 of 20,000 (`scripts/archive/analysis/column_f66r.py`).

**The check of the shapes on the scans did not confirm it** (`docs/pozorovani/cisla.md`, section "Column on f49v and the circle on f57v: is it the same row?", with comparison crops):

- The small arc from the column is **not** the last sign of the circle. That one is a fork with three arms; the circle of the partner has no small arc at all. On the scan at double resolution its three occurrences are moreover three different shapes: a clean arc, an arc with a little tooth like a three, and an almost closed small ring (`docs/pozorovani/skeny_dluhy.md`, section B1).

![f49v, small arc from the column against the places of the row on f57v](../../images/znacky/f49v_obloucek_proti_f57v.jpg)
- The `e` from the column is **not** the sign from the 16th place of the circle. On the scan of f49v at double resolution (`data/scans/f49v_full.jpg`, the sign has 20 to 45 points instead of ten) it is in three legible occurrences a small round `c` without a long straight upper stroke, that is the ordinary `e` of the text. The sign of the circle is a hook with a long straight stroke to the right, almost twice as wide as high. The fourth occurrence (line 5) is a tiny mark of half size and cannot be told.

![f49v, e from the column against the 16th place of the row on f57v](../../images/znacky/f49v_e_proti_f57v.jpg)
- The "two" from the column is not the same shape as the `r` in the third line. It is the second of the two shapes that the transcription writes `r` in the circle (12th place), whereas the `r` from the third line is the first of them (4th place). The row on f49v is thus once `p o r y e ɔ` and twice `p o 2 y e ɔ`.

With what is certain, the column reads places 9, 1, 4 or 12 and 15; `e` and the small arc have no place in the circle. Such a good agreement of order is given by 46 % of all orders of six (`scripts/archive/analysis/column_ring_order.py`). The order thus proves nothing and the common signs in the circle do not even stand next to each other. My number "7 of 20,000" held only for identifications that do not hold.

What held:

- **Common shapes:** `p` (9th place of the circle), `o` (1st), `r` as the "question mark" (4th), the "two" (12th), `y` (15th), `k` (7th), `d` (3rd).
- **Two shapes of `r`:** the circle has at the 4th and 12th place two different signs and the column on f49v uses both and distinguishes them the same way. This is the firmest link of the two pages.
- **[Digits 1 to 5](./cisla.md#2-digits-1-to-5)** stand at the second to sixth sign (`o r y e ɔ`) and do not visibly differ from the column in colour or saturation of the ink. At full resolution the shapes of the digits are those of the foliation (an upright open four, a five like a wave with a little flag, a three with a flat top, a two like a lying "z"), not the shapes of the marks of the quires. The shade does not confirm it: the stroke is about a quarter thinner than the stroke of the column, digits 2 to 5 are pale brown and paler than the foliation, the one is darker than the others. Further digits lower on the margin are not there. Who wrote them and when remains undecided (`docs/pozorovani/skeny_dluhy.md`, section B2).

![digits from the margin of f49v against the foliation and the marks of the quires](../../images/znacky/f49v_cislice_proti_foliaci.jpg)
- **The circle and the figures:** each of the four repetitions of the row lies above one of the four figures; the row starts on the diagonals between the figures.

## f66r: the same signs, the order inconclusive

Of the 34 signs of the column, 28 stand according to the transcription on the circle from f57v. On the scan it was confirmed that `c` and `@172` (22nd and 23rd sign of the column) are the same shapes as the 16th and 17th place of the circle and stand in the same order. The sign transcribed `@169` on the contrary does not correspond in shape to the circle. Runs through the circle:

![f66r, signs from the column against the places of the circle on f57v](../../images/cisla/f66r_kruh_srovnani.jpg)

```
y | o y | d | o p @169 | x | d y | p | p y | o d p c @172 | x t | o l r t | o x p | d
```

The second half looks like runs starting at `o`, but against shuffling it does not stand: steps back 12 against 14.5 (equally good in 9 % of shuffles), the longest run 5 signs (7 %). What is common is thus the stock of signs, not provably the order.

A mark says nothing measurable about the content of its line, neither here nor on f49v (`docs/pozorovani/ocima_kontroly.md`, `scripts/archive/analysis/column_f49v.py`).

## The column of words on f66r

Fifteen words, of which five do not occur elsewhere in the manuscript at all (`salf`, `fary`, `qotesy`, `qolsa`, `raral`) and another three at most four times. Only `qokal` (194×) and `saiin` (126×) are common.

By construction they are not ordinary words. Three end in `-ary` and differ only in the first sign (`rary`, `dary`, `fary`), three begin with `sal-` and differ only in the last (`sals`, `salf`, `saly`), two end in `-aly`. That is what a table looks like where one part holds and the other alternates, not text.

## f57v: marks in twos and a word after them

> !! **Candidate for the key.** In the first and third ring of f57v a third of the pieces is a single sign (32 and 35 %), in the fourth 79 %. Ordinary text has 3 %, other circular texts of the manuscript a median of 3 % and at most 17 %. The signs go in twos or threes and after them stands a word, similarly as in the columns on f66r. After measuring the scan: a conversion table read along the ray it is not (the rings are not aligned), rather a text that lists the marks next to words.

From the transcription (square brackets = single sign):

```
1st ring: [v] saly soeos vs ar okees [o][d] soefchees lg sos okey defo [f][o] rkedam [sh] ofol sar ddal yty
          [s][y] daiir otey dshdy dkals otypchchy [a][r] opaiin dal karody vrokeey daram qokar okal okal
          [d][o][l] shkeal dydas [o][k] sher saiin
3rd ring: daiin otey ofchey shes [o][d] okeeod [l][o] lkeeol dkedar yf aros [s][y] chedaiin [k] eeety
          [x] deeodal vo tchor [ch] kedar dal [@172] daiin aiin otal daro [v]
4th ring: [o][v][l][r][m] aiin [d][@170][c][f][s][y][l][k][x][l][r] @171ar [o][r][a][t][l][s][d][y]
          dar teodar otodal sheky oteeody [x][s][l]
```

**Measured on the scan** (`docs/pozorovani/f57v_kotouc.md`, straightened rings in `images/cisla/f57v_pasy.jpg`, tables `data/f57v_prstence.tsv` and `data/f57v_polozky.tsv`):

![f57v, four rings straightened into bands with a common angular axis](../../images/cisla/f57v_pasy.jpg)

What held:

- **Single signs are really separated** by a gap from the word after them and from each other (gaps of 1.8° and 3.6°, inside words up to 0.6°). They are not readings of the transcriber. On the scan there are five more items "marks + word" than in the transcription.
- **Eight circles have one centre** with an accuracy of three points, that is a compass and one prick.
- **The pairs `o d` and `s y`** stand in the first and third ring almost above one another (shift 4.4° and 5.4°). By chance it would come out about once in a thousand, but it was looked for only after a hint.

![f57v, pairs o d and s y in the first and third ring almost above one another](../../images/cisla/f57v_od_sy.jpg)
- **The stock of marks** of the fourth ring is the same as in the row of seventeen (24 of 28 single signs).

What did not hold:

- **The rings are not aligned with each other.** Against a mark of the row there does not regularly stand a word from the neighbouring ring: the distance of the mark from the nearest word start is the same as at any turn of the ring (43 to 99 % of turns are equally good). The page is thus not a conversion table to be read along the ray.
- **The four quarters do not carry the same words.** Against the same mark in the four repetitions there do not stand the same or similar words any more often than with a shift of the quarters. The text of the first and third ring runs round as a continuous line.
- **The marks are not laid out on divisions.** The spacing fluctuates from 2.5° to 8.0° and follows the width of the sign; they are written like text. Dividing ticks, pricks on the perimeter, an arrow or a pointer on the page are not there and nothing suggests a rotating part.
- **The word after the marks does not begin with the first and does not end with the last mark.** It fits only for `[o][d] okeeod` (and half for `[l][o] lkeeol`, which stands right after it): 1 of 15 items, when shuffling words it comes out the same or more in 30 % of cases. My by-eye observation does not hold.
- The fourth ring does not repeat the row and does not keep the order of the row of seventeen.

What remains: the page is exceptional in **what** stands on it (a row of marks four times, a third of the pieces single signs, marks in twos before a word), not in **how** it is laid out. [As a drawing of an aid on which the word is read off against a mark](../../remotefox_analyza_kola_pokusy.md#is-f57v-a-sketch-of-a-disc-on-which-a-word-is-read-against-a-mark) it did not hold. It held as a text that lists the marks and puts them next to words, that is rather an exposition about marks than a scale.

## Is f66r a glossary? (sign ↔ word)

RemoteFox's question: two columns side by side, words and signs, [look like a glossary](../../remotefox_analyza_kola_pokusy.md#is-f66r-a-dictionary-sign-word). Test: `scripts/archive/analysis/glossary_f66r.py`, output `data/results/2026-10-02_glossary_f66r/glossary_f66r_run.txt`. The positions of words against signs are read off the scan (`docs/pozorovani/cisla.md`) and remeasured (`docs/pozorovani/skeny_dluhy.md`, section B3, table `data/f66r_sloupce.tsv`): twelve words of fifteen sit unambiguously, three stand on the edge between two signs (`saiin`, `qolsa`, `raral`). Check: the same words dealt anew among their places.

![f66r, centres of words and signs in the left margin and the start of the text lines](../../images/znacky/f66r_sloupce_polohy.jpg)

| word | sign next to it | sign below it |
|---|---|---|
| `rary` | `y` | `o` |
| `sals` | `s` | `sh` |
| `qor` | `y` | `d` |
| `dary` | `f` | `@169` |
| `ykeol` | `x` | `air` |
| `saly` | `sh` | `y` |
| `salf` | `f` | `f` |
| `fary` | `y` | `o` |
| `qotesy` | `d` | `s` |
| `ykaly` | `c` | `@172` |
| `doly` | `x` | `t` |
| `saiin` | `o` | `@195` |
| `qokal` | `r` | `t` |
| `qolsa` | `o` | `x` |
| `raral` | `p` | `d` |

| what was measured | f66r | on a new dealing | the same or more |
|---|---|---|---|
| the word ends with the sign it stands next to | 4 of 15 | 1.7 | 3 % |
| the word ends with that sign or the sign below it | 5 of 15 | 2.2 | 2 % |
| the word begins with that sign | 1 of 15 | 1.7 | 86 % |
| words at the same pair of signs are similar | 0.75 | 0.25 | 6 % |
| the word stands in the line of text at its height | 0 of 15 | 0.0 | |
| a word one sign different stands in that line | 2 of 15 | 1.2 | 34 % |

What it says:

- **A gloss to the text it is not.** None of the words stands in the line next to which it is written, and on the whole page there are only two of fifteen.
- **A glossary "one sign = one word" it is not either.** There are 34 signs and 15 words, and the same sign stands at different words (`y` at `rary`, `qor` and `fary`; `f` at `dary` and `salf`).
- **But there is something between the word and the sign.** The word ends with the sign it stands next to four times (`rary`·`y`, `sals`·`s`, `salf`·`f`, `fary`·`y`), and among them are both the strangest endings, `-s` and `-f`, which otherwise almost do not occur at the end of a word. Both words at the pair of signs `y o` are `rary` and `fary`.
- It is weak: fifteen words and eight measures tried. A chance of 2 to 3 % at one measure of eight is not a finding. The number does not stand on the uncertainty of positions: the four agreements are at words that sit unambiguously, and when any of the three borderline words is moved to the neighbouring sign, 4 of 15 remain (on a new dealing 1.66; the same or more 3.3 %).

The nearest reading that fits: not a glossary of meanings, but **a table of examples for marks**, that is a word that ends with the mark. That is what a primer or a key to the writing looks like: a mark and a model word.

## What follows

- Three pages share a stock of marks that almost do not occur in the ordinary text. The circle on f57v is the most complete (seventeen marks), the columns on f49v and f66r take a part from it.
- On f49v five marks after the opening mark are taken, always the same and in the same order, and somebody numbered them 1 to 5. But the order is not the order of the circle.
- The column of words on f66r is written by the same hand and ink as the text and stands at every second to third sign of the column, without a regular step.
- The content of a line cannot be told from the mark. Whether it is a setting of the aid for the line, changes something that our measures do not see, or there are too few lines per mark (three to five).

## Searching for other places

The whole transcription (`docs/pozorovani/znacky_nastaveni.md`, `scripts/archive/analysis/setting_marks.py`) and the margins of 207 scans (`docs/pozorovani/okraje_skenu.md`):

- **There is no other column of marks at the lines.** The row `o r y e` does not return anywhere, vertically or horizontally, and a piece of the seventeen from f57v of four or more signs does not either.
- **[Scales inside drawings](../archiv/EXPERIMENTY_do_2026-10-29.md#pocitaji-stupnice-uvnitr-kreseb):** the outer ring of f67r2 (groups of vertical strokes crossed by a horizontal one, with dots and small rings between them), f67v (boxes with three to five tiny signs), rosettes (a small circle with groups of three strokes), f70r1 (nine small rings in a row), f69r (six single signs between the points of the star). The counts are counted in `docs/pozorovani/skeny_dluhy.md`, section C: f67r2 has 12 combs with 4 to 8 teeth and at least 23 short groups of 2 to 4 strokes; f67v has 24 visible boxes, in each four marks in a cross, and they are not letters; the small circle on the rosettes has 8 groups of three strokes; the row of small rings on the rosettes has 8 to 9 rings, on f70r1 there are 9; on f69r there is in addition a band with six groups of strokes. No row of counts grows by one like a counter and the seventeen does not appear anywhere.

![f67v, all 24 visible boxes enlarged, with the angle of the start](../../images/znacky/f67v_ramecky_24.jpg)

![f70r1, the row of small rings at the start of the outer ring, enlarged](../../images/znacky/f70r_rada_krouzku_zvetsena.jpg)
- **The first sign of a line steps.** Under one another there almost never stands the same first sign (267 against the expected 492), two lines lower on the contrary more often (569). And the alternation has a direction: `q` above `ch` 37 times and the other way round 12 times, `q` above `y` 41 to 18, `y` above `d` 58 to 33. With a random turning of the pairs such an asymmetry does not come out even once in a thousand. It is not a fixed cycle, but it behaves like a mark that shifts with every line, that is the same as the column on f49v, only written directly in the line.

## What to verify

Done (`docs/pozorovani/skeny_dluhy.md`): the scan of f49v at double resolution is downloaded and neither the `e` nor the small arc from the column has a counterpart in the circle; pieces of the same row elsewhere in the transcription or on the margins of scans are not there (section "Searching for other places" above).

Remaining:

1. Who wrote the digits 1 to 5 on f49v and when. The shape points to the hand of the foliation, the shade does not; it needs literature or a palaeographer.
2. Why the column on f49v takes from the circle exactly places 1, 4, 9, 12 and 15 and two signs that are not in the circle.
3. The four repetitions of the row on f57v against the four figures in the middle: where the row starts.
4. Other folios of the herbal are in the folder only at half resolution (width 1500 points); what was written about them earlier as "cannot be told on the scan" may change after downloading at full resolution.
