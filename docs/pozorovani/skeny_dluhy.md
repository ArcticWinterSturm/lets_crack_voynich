# Debts on the scans: f49v and f66r at full resolution, scales in the drawings

*Observation, 2 to 3 Oct 2026. Assignment from RemoteFox: get better scans of f49v and f66r, decide on them three open questions from `docs/pozorovani/cisla.md` and `docs/pozorovani/rada_znacek.md`, and count the marks in the "scales" inside the drawings that `docs/pozorovani/okraje_skenu.md` only described. It is a description of what is visible, not an interpretation.*

## Summary

- **The scan of f49v exists in double resolution** (2935 × 3769 pixels instead of 1500 × 1926) and is downloaded as `data/scans/f49v_full.jpg`. A sign in the column is now 20 to 45 pixels instead of ten. For f66r the service offers nothing more: we already had 2793 × 3707.
- **Decided: the `e` from the column of f49v is not the sign from the 16th place of the [row](rada_znacek.md) on f57v.** In the three legible occurrences it is a small round `c` without a long straight top stroke. The fourth occurrence (line 5) is a tiny mark of half size and cannot be recognized.
- **Decided: the little arc from the column of f49v has no partner in the row on f57v.** The three occurrences are moreover three different shapes (a pure arc, an arc with a notch like a three, an almost closed ring).
- **Decided partly: the numerals 1 to 5 on f49v have the shapes of the foliation, not the shapes of the quire marks.** The four is upright and open, the five is a wavy line with a flag, the three has a straight top, the two is a lying "z". That is exactly what the numerals in the folio numbers look like. The quire marks on the same folios write the four as a loop and the five as a hook, that is in the older way. The shade is brown as in the column, the stroke is somewhat thinner. There are no further numerals in the margin.
- **Confirmed: the assignment of words to signs on f66r.** Twelve words of fifteen fit unambiguously, three are on the edge between two signs (`saiin`, `qolsa`, `raral`). The constant `PLACE` stays as it was. [The numbers of the test do not change](rada_znacek.md#the-column-of-words-on-f66r) with any of the neighboring variants either: 4 of 15, 1.7 with a new deal, the same or more in 3%.
- **The scales in the drawings counted.** f67r2: 12 long "combs" and at least 23 short groups of 2 to 4 strokes, the counts neither grow nor repeat regularly. f67v: 24 visible boxes, in each four marks in a cross, no letters. [Rosettes](../popisky/fRos.md): the small circle has 8 groups of three strokes, the row of small rings on stalks has 8 to 9 rings (not 6). f70r1: 9 small rings. f69r: 6 signs in 6 fields and in addition a strip with six groups of strokes that nobody has described so far.
- **Undecided:** who wrote the numerals on f49v and when (the shape points to the hand of the foliation, the ink does not); the counts of teeth in the combs of f67r2 are uncertain by one; the section 250° to 283° of the ring f67r2 is illegible; two boxes of f67v are hidden in a fold.

## A. Better scans

The Yale service (IIIF Image API, the address of the manifest is in `scripts/glyphs/fetch_scans.py`) returns for each folio a file `info.json` with dimensions.

| folio | image number in the service | largest dimension in the service | what was in the project | what is there now |
|---|---|---|---|---|
| f49v | 1006171 | 2935 × 3769 | 1500 × 1926 (`data/scans/f49v.jpg`) | 2935 × 3769 (`data/scans/f49v_full.jpg`) |
| f66r | 1006192 | 2793 × 3707 | 2793 × 3707 (`data/scans/f66r.jpg`) | the same, a copy in `data/scans/f66r_full.jpg` |

- f49v was in the project in half resolution. Why, I do not know; `fetch_all.py` asks for `full/full`, and that returned 2935 × 3769 today. Equally small ones (width 1500) are most of the herbal in `data/scans/`, so the same debt probably holds for other folios.
- f66r is byte for byte the same file as before. The service offers no larger one (the highest level in `info.json` is 2793 × 3707).
- Downloaded one request at a time with a pause of 4 seconds: the manifest, twice `info.json`, two images.

![f49v, the column before the lines at full resolution; on the left lines 1 to 13 with numerals, on the right lines 14 to 26](../../images/znacky/f49v_sloupec_plne_rozliseni.jpg)

## B. Three questions

### B1. f49v: `e` and the little arc against the row on f57v

All crops are at the same scale (a pixel of the scan of f49v and a pixel of the scan of f57v are enlarged equally, both pages have almost the same width in pixels).

![Top: e from the column of f49v in lines 5, 13, 20 and 24; middle: the 16th place of the row on f57v in four repetitions; bottom: the 22nd sign of the column on f66r](../../images/znacky/f49v_e_proti_f57v.jpg)

The sign at the 16th place of the row of f57v is a hook downward on the left from which a long straight stroke leads to the right. It is about 45 pixels wide and 25 tall, thus almost twice as wide as tall. In the first repetition the stroke is separated from the hook. On f66r it is exactly the same shape.

| occurrence on f49v | what is visible | same shape as the 16th place of f57v? |
|---|---|---|
| line 5 | a tiny mark, about 12 pixels, half against the others; a hook with a short beak | **cannot be recognized**; the long stroke is not there |
| line 13 | a round `c`, about 18 pixels wide and 22 tall, without a top stroke | **no** |
| line 20 | a round `c` with the top bent inward | **no** |
| line 24 (the remainder at the end of the column) | a narrow tall `c`, almost a parenthesis; a dot above it | **no** |

The sign in the column of f49v is the ordinary `e` of the text, it just stands alone. The sign of the row of f57v is a different sign. The previous "cannot be recognized, rather no" changes to "no".

![Top: the little arc from the column of f49v in lines 6, 14 and 21; below it places 4, 12, 13, 17, 14, 15, 1 and 16 of the row on f57v](../../images/znacky/f49v_obloucek_proti_f57v.jpg)

| occurrence on f49v | what is visible | same shape as some sign of the row of f57v? |
|---|---|---|
| line 6 | a pure crescent open to the left, like a right parenthesis | **no**; no place of the row is a bare arc |
| line 14 | an arc open to the left with a notch in the middle, the shape of a small three | **no** |
| line 21 | an almost closed ring with a gap at the bottom left, larger and thicker than the `o` in the column | **no**; nearest is the ring from the 1st place, but it is not closed |

- The nearest shapes of the row are the top arcs of the "question mark" (4th place) and of the "two" (12th place), but both have a foot or a stroke at the bottom that the little arc does not have.
- The three occurrences of the little arc are not one shape. That it is the same sign follows only from its place in the repeated six, not from how it looks.

For completeness the whole row of seventeen in four repetitions:

![f57v, second ring: 17 places of the row in four repetitions, each sign set upright](../../images/znacky/f57v_rada_17x4.jpg)

### B2. f49v: numerals 1 to 5

![Top: numerals from the margin of f49v; middle: folio numbers (foliation) on f15r, f23r, f34r, f45r and f54r; bottom: quire marks 1 to 5 on f8v, f16v, f24v, f32v and f40v](../../images/znacky/f49v_cislice_proti_foliaci.jpg)

**Shapes.**

| numeral | in the margin of f49v | in the foliation | in the quire marks |
|---|---|---|---|
| 1 | a short thick vertical stroke, darker than the others, in a pinkish stain | a vertical stroke with a foot | in words (`pm9`) |
| 2 | a lying "z": a straight top, a slanting stroke, a straight base | the same lying "z" | a round two with a loop |
| 3 | a straight top, a wavy line under it | the same: a straight top and a wavy line | two arcs one above another |
| 4 | upright, open, like today's | the same upright | a loop (an old shape, similar to an "8" with little legs) |
| 5 | a wavy line like an "S" with a flag to the right | the same wavy line with a flag | a hook similar to "y" or "7" |

- The numerals in the margin have in all four comparable cases the shape of the foliation and in two cases (4 and 5) clearly differ from the shapes in the quire marks. The quire marks write the four as a loop and the five as a hook, that is in the manner of the 15th century. The upright four and the five as an "S" with a flag are later shapes, from the end of the 15th century on.
- This is a comparison within the manuscript, not dating. It says only that the numerals in the margin of f49v belong by shape to the foliation, not to the quire marks.

**Stroke and shade.** Measured on the darkest pixels of the stroke against the parchment around (`f49v_full.jpg`):

| what | width of the stroke (pixels) | how much darker the stroke is than the parchment | brownness of the stroke against the parchment (red minus blue) |
|---|---|---|---|
| numerals 1 to 5 | 2.6 to 3.7; center 2.9 | 62 to 83 | 3 to 12 |
| signs of the column next to them (lines 2 to 4) | 3.4 to 4.5 | 57 to 99 | 10 to 16 |
| text next to them (lines 2 to 4) | 3.5 to 4.5 | 73 to 88 | 13 to 16 |

- The stroke of the numerals is about a quarter thinner and somewhat less brown than the stroke of the column and the text. The difference is small, at the limit of what the scan can bear.
- The one is different from the other four: darker, almost gray-black, and it stands in a pinkish stain. The numerals 2 to 5 are pale brown.
- The ink of the foliation is dark, gray-brown on the scans. The numerals 2 to 5 in the margin are paler than the foliation. The shape thus speaks for the hand of the foliation, the shade does not confirm it.

**Further numerals lower in the margin: there are none.** I went through the margin to the left of the column over the whole height of the page in crops with an equalized background and strong contrast. In the second and third six there are no numerals. To the left of line 19 there are three dark dots side by side, at line 14 one dot; none has the shape of a numeral. To the right of the four there is a pale smudge, perhaps an offset.

![f49v, margin at lines 1 to 7: on the left the scan, on the right the same with an equalized background](../../images/znacky/f49v_okraj_kontrast_0.jpg)

![f49v, margin at lines 14 to 22; at line 19 three dots](../../images/znacky/f49v_okraj_kontrast_1.jpg)

![f49v, margin at lines 22 to 26 and under the text](../../images/znacky/f49v_okraj_kontrast_2.jpg)

### B3. f66r: words against signs and lines

The table is in `data/f66r_sloupce.tsv`: 15 words, 34 signs and 32 lines, for each the vertical coordinate of the center in scan pixels, the top and bottom edge, for words the nearest and second nearest sign with the distance. The center of a word is the center of the band of small letters (without ascenders and descenders), the center of a sign is the center of its ink, for a line `y_dolni` is the baseline. I first read the positions off by eye and then re-measured them by computation; they differ by at most 8 pixels.

![f66r, left margin in two halves: in red the centers of words, in blue the centers of signs with their order, in green the baselines of the lines of text](../../images/znacky/f66r_sloupce_polohy.jpg)

| word | center (y) | nearest sign | distance | second nearest | distance | assignment so far | verdict |
|---|---|---|---|---|---|---|---|
| `rary` | 349 | 1 (`y`) | 24 | 2 | 83 | 1 | fits |
| `sals` | 497 | 3 (`s`) | 7 | 4 | 54 | 3 | fits |
| `qor` | 637 | 5 (`y`) | 11 | 6 | 40 | 5 | fits |
| `dary` | 797 | 8 (`f`) | 17 | 7 | 55 | 8 | fits |
| `ykeol` | 936 | 10 (`x`) | 21 | 11 | 51 | 10 | fits |
| `saly` | 1117 | 13 (`sh`) | 14 | 12 | 51 | 13 | fits |
| `salf` | 1284 | 15 (`f`) | 21 | 14 | 52 | 15 | fits |
| `fary` | 1453 | 17 (`y`) | 13 | 16 | 73 | 17 | fits |
| `qotesy` | 1630 | 19 (`d`) | 21 | 20 | 46 | 19 | fits |
| `ykaly` | 1792 | 22 (`c`) | 11 | 21 | 60 | 22 | fits |
| `doly` | 1960 | 24 (`x`) | 18 | 25 | 40 | 24 | fits |
| `saiin` | 2093 | 26 (`o`) | 23 | 27 | 36 | 26 | fits, but narrowly |
| `qokal` | 2245 | 29 (`r`) | 10 | 30 | 60 | 29 | fits |
| `qolsa` | 2406 | 31 (`o`) | 20 | 32 | 27 | 31 | on the edge between 31 and 32 |
| `raral` | 2559 | 34 (`d`) | 21 | 33 | 47 | between 33 and 34 | on the edge; by the center nearer 34, by the baseline nearer 33 |

- A line of text is 60 to 75 pixels tall, so a distance up to 25 pixels means "at the height of that sign" and a distance around 50 means "half a line aside".
- **Twelve words fit unambiguously** (the second nearest sign is at least twice as far).
- **`saiin`** stands between the 26th and 27th sign, nearer 26.
- **`qolsa`** stands almost exactly between the 31st and 32nd sign (20 and 27 pixels).
- **`raral`** stands at the lower end of the gallows `p` (33rd) and at the upper end of `d` (34th). Measured by centers it is nearer 34th, measured by baseline (the lower end of the leg of `p` is at 2545, the baseline of the word 2573, the baseline of `d` 2620) it is nearer 33rd. "Between the 33rd and 34th" thus holds.
- The spacings of the words in signs stay 2, 2, 3, 2, 3, 2, 2, 2, 3, 2, 2, 3, 2, 2.

**The constant `PLACE` in `scripts/archive/analysis/glossary_f66r.py` does not change.** I tried to move the three borderline words to a neighboring sign in a working copy of the script (I did not run the project script again, because nothing in it changed):

| assignment | the word ends with the sign next to it | with a new deal | the same or more | ends with that sign or the sign under it | with a new deal | the same or more |
|---|---|---|---|---|---|---|
| so far | 4 of 15 | 1.66 | 3.3% | 5 of 15 | 2.19 | 2.0% |
| `raral` at 34th | 4 of 15 | 1.66 | 3.3% | 5 of 15 | 2.19 | 2.0% |
| `saiin` at 27th | 4 of 15 | 1.66 | 3.3% | 5 of 15 | 2.39 | 4.2% |
| `qolsa` at 32nd | 4 of 15 | 1.66 | 3.3% | 5 of 15 | 2.19 | 2.0% |
| all three moved | 4 of 15 | 1.66 | 3.3% | 5 of 15 | 2.39 | 4.2% |

The main number (4 of 15, 1.7, 3%) does not stand on the uncertainty of positions: the four agreements (`rary`·`y`, `sals`·`s`, `salf`·`f`, `fary`·`y`) are all at words that fit unambiguously.

**Signs against the lines of text.** There are 32 lines. In the upper half a sign stands at every line (signs 1 to 17 at lines 1 to 17, with a deviation up to 33 pixels). The eighteenth sign (`o`, 1537) has no line of its own: it stands at the height of the upper loop of the large first sign of the paragraph, between lines 17 and 18. Lower down the signs are denser than the lines and several of them stand between two lines:

| sign | center (y) | nearest line | distance | what the script assumes (`LINE`) |
|---|---|---|---|---|
| 26 (`o`) | 2067 | 24 | 32 | 25 |
| 27 (`@195;`) | 2129 | 25 | 16 | 25 |
| 29 (`r`) | 2235 | 26 | 36 (to line 27 it is 37) | 27 |
| 32 (`x`) | 2433 | 29 | 17 | 30 |
| 33 (`p`) | 2509 | 31 | 35 (to line 30 it is 33) | 31 |

The table `LINE` in the script thus differs from the measurement by one line for signs 26 and 32. I did not change it (the assignment allows only `PLACE`). For the tests "a word stands in a line at its height" this has an influence only for the words `saiin` and `qolsa`; the result of those tests was zero of fifteen.

## C. Scales in the drawings

Angles at rings are measured from the vertical clockwise, as in `docs/pozorovani/f57v_kotouc.md`.

### f67r2: the outer ring

![f67r2, the outer ring straightened into six bands of 60°; the red numbers are angles](../../images/znacky/f67r2_prstenec_narovnany.jpg)

The description in `okraje_skenu.md` was imprecise. The strokes do not stand in one ring alternating with the [red words](../popisky/f67r2.md); the red words form a ring of their own inside and the band with marks runs continuously outside. In the band there are four kinds of elements:

- **short group:** a horizontal stroke with 2 to 4 vertical strokes across it;
- **comb:** a long block, at both ends 2 to 5 vertical strokes, between them two rows of tiny slanting teeth or small rings one above the other;
- **colon:** two dots or two small rings one above the other;
- **yellow section:** a piece of the band filled with yellow color.

The row along the circumference (K with a number is a short group and the count of vertical strokes, H with a number is a comb and the count of teeth in the upper row, `:` a colon, Y a yellow section):

| angle | elements |
|---|---|
| 350° to 60° | K2, H8, Y, K3, `:`, K4, Y, H6, H6 (small rings), Y |
| 60° to 120° | H7, `:`, K2, H6 (small rings, pale), `:`, K2 or K3, Y, H8 |
| 120° to 180° | K3, `:`, K3, `:`, Y, H8, H with 4 pairs of dots, K2, Y, H8 |
| 180° to 250° | K2, Y, K3, `:`, K2, Y, K2, `:`, K2, Y, K3, `:`, K2, Y, K2, `:`, K1 or K2, Y, K?, K3, K2 or K3 |
| 250° to 283° | illegible (a stain and a break of the parchment) |
| 283° to 350° | K3, `:`, K2, H7, K3, `:`, H5 or H6 (small rings), H7, Y |

- **There are 12 combs** and all stand in the upper and right part of the circle (300° over 0° to 177°). They have in order 7, 5 to 6, 7, 8, 6, 6, 7, 6, 8, 8, 4 and 8 teeth. Three combs have small rings instead of teeth. The counts neither repeat regularly nor grow.
- **Short groups legible are 23**, in the illegible section there is room for another five or six. They have 2, 3 or 4 vertical strokes: a two at least 10 times, a three at least 8 times, a four once, four groups I cannot decide. A five or a six does not occur.
- **Colons legible are 11.**
- **The lower left part (180° to 250°) is regular:** a short group, a yellow section, a short group, a colon, and so on, with a step of about 5.8° per group. Combs are not there at all.
- Twelve combs and twelve red words are the same number, but they do not stand against each other: the words are spread over the whole circumference, the combs only over two thirds.
- Of the numbers 4, 5, 6, 12, 17: twelve is the number of combs; four and six appear only as individual counts of strokes or teeth, seventeen nowhere.

### f67v: boxes in the outer ring

![f67v, the outer ring straightened into six bands of 60°](../../images/znacky/f67v_prstenec_narovnany.jpg)

- The ring is composed of units **box, word, box**, between the units there is a gap. Each word thus has a box before it and after it.
- **Visible units are 12, boxes 24.** Between 71° and 113° the ring is hidden in a fold of the folio; by the spacing (a unit takes about 20.5°) two more units fit there, so altogether probably 14 units and 28 boxes. Between 248° and 305° the ring is absent altogether, the circle is open there.

![f67v, all 24 visible boxes enlarged, with the angle of the beginning](../../images/znacky/f67v_ramecky_24.jpg)

**What is in the boxes.** They are not signs in two rows. In each box there stand **four marks in a cross**: one at the top side, one at the left, one at the right and one at the bottom, all point inward, the center is empty.

| boxes | form of the marks | count of marks |
|---|---|---|
| 1 to 10 (306° to 46°) | small loops on a stalk: on the left like a "p", on the right like a "q", at the top a hanging "u", at the bottom an "n" | 4 in each |
| 11 (49.5°) | strokes; the right one doubled | 5 |
| 12 to 20 (67° to 200°) | short straight strokes | 4 in each |
| 21 (204.5°) | strokes; the bottom one doubled | 5 |
| 22 (220.5°) | strokes; the right and bottom one doubled | 6 |
| 23 (227.5°) | strokes; the bottom one doubled | 5 |
| 24 (243°) | strokes; the bottom edge cut off | 3 visible |

- The row of counts along the circumference: 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 4, (fold), 4, 4, 4, 4, 4, 4, 4, 4, 5, 6, 5, 3+. The count is steady, four; deviations are doubled strokes in four boxes.
- **Against the [row of seventeen](rada_znacek.md) from f57v: nothing in common.** The marks in the boxes are not letters. The loops in the first ten boxes recall `o` or `y` only by having an eye; in the next fourteen the same figure is drawn by four strokes. It is a repeated picture (a square with four projections inward), not writing.

### Rosettes, lower left quarter: the small circle

![Rosettes, a small circle with a double circumference](../../images/znacky/fRos_kruh_s_dilky_zvetseny.jpg)

- Between the two circles of the circumference there are **8 groups** at 45°: top, top right, right, bottom right, bottom, bottom left, left, top left.
- The row of counts from the top group clockwise: **3, 3, 3, 3 or 4, 3, 3, 3, 3.** The group at the bottom right is fused and I cannot exclude a fourth stroke. Altogether 24, or 25 strokes.
- Inside there is a mark of two strokes at a right angle with a loop at the top and a small ring at the end of the horizontal stroke. Around the circle stand [short words](../popisky/fRos.md).

### Rosettes, upper right corner: the row of small rings on stalks

![Rosettes, a row of small rings on stalks](../../images/znacky/fRos_rada_krouzku_zvetsena.jpg)

- There are **8 certain small rings and a ninth uncertain** (the first from the left is rather a small box than a ring). The earlier figure 6 does not hold. Above the last ring on the right there is a dot too.
- Each small ring hangs under a pair of little arcs. The row goes along an arc from bottom left to top right. The second row without rings is the row of little arcs above them.

### f70r1: the row of small rings at the beginning of the outer ring

![f70r1, the row of small rings at the beginning of the outer ring](../../images/znacky/f70r_rada_krouzku_zvetsena.jpg)

- **9 small rings** closely one after another, the first two are joined. Before them two or three dots, after them one sign, a short word and a sparse row of about ten dots.

### f69r: signs between the points of the star and the strip with strokes

![f69r, the center of the circle with a six-pointed star](../../images/znacky/f69r_stred_zvetseny.jpg)

- The star has 6 points and between them 6 fields; in each field stands one mark: at the top left `y`, at the top `d`, at the top right `o`, on the right a small sign with a loop and a tail, at the bottom a sign similar to `s`, at the bottom left a double sign (transcription `ed`). The count is 6, none repeats.
- Each point of the star ends with a section of **3 dark segments** (at the top point perhaps 4). The row: 3 or 4, 3, 3, 3, 3, 3.

![f69r, a strip with groups of strokes in one field of the circle, rotated to horizontal; the center of the circle is on the left](../../images/znacky/f69r_pruh_s_carkami.jpg)

- **A new finding:** in one of the fields between the rays (to the upper right from the center) there is no word, but a narrow strip divided into **6 groups of vertical strokes separated by single dots**. From the center outward the groups have about 3, 3 to 4, 4, 5, 5 and 4 strokes (the last is faded). The strip widens outward and strokes increase with the width. In `okraje_skenu.md` this strip is not.

### Summary of counts

| place | what is counted | row of counts | steady, growing, repeating? |
|---|---|---|---|
| f67r2, combs | teeth in a comb | 7, 5 to 6, 7, 8, 6, 6, 7, 6, 8, 8, 4, 8 | 12 combs; counts fluctuate between 6 and 8 |
| f67r2, short groups | vertical strokes | 2 and 3, once 4 | alternate without a rule |
| f67v | marks in a box | 4, exceptionally 5 or 6 | steady |
| rosettes, small circle | strokes in a group | 3, 3, 3, 3 or 4, 3, 3, 3, 3 | steady; 8 groups |
| rosettes, small rings on stalks | small rings | 8 or 9 | one row |
| f70r1 | small rings | 9 | one row |
| f69r, fields of the star | signs | 6 | one row, each different |
| f69r, points of the star | segments | 3 (once perhaps 4) | steady |
| f69r, strip | strokes in a group | 3, 3 to 4, 4, 5, 5, 4 | 6 groups; grows with the width of the strip |

The numbers that the assignment asks about: **4** is the number of marks in each box of f67v. **6** is the number of fields and signs on f69r and the number of groups in the strip there. **12** is the number of combs on f67r2 (and of red words) and the number of visible units on f67v. **5** appears only as an individual count of strokes. **17** does not appear anywhere. No row of counts grows by one like a counter.

## What I am unsure about

- **Teeth in the combs of f67r2.** A tooth is 3 to 4 pixels and the two rows merge. I take the counts with an uncertainty of one, for two pale combs (82° to 95° and 320° to 330°) of two. The number of combs (12) and the fact that in the section 180° to 250° there is none is certain.
- **The section 250° to 283° on f67r2** I cannot read. Whether there is a thirteenth comb there I do not know; from the surroundings I expect short groups there.
- **Counts of strokes in the short groups of f67r2.** For some I cannot decide whether the first vertical stroke belongs to the group or is the end of the horizontal stroke. A two against a three is therefore uncertain for four to five groups.
- **The fold on f67v.** The two units under the fold are an estimate from the spacing, not an observation.
- **The age of the numerals on f49v.** The shape says "like the foliation", the shade is paler than the foliation and nearer the column. I compared the foliation only on five folios and in scans of half resolution. The dating of the shapes of numerals (when which form of the four and five was used) I give from general knowledge, I did not verify it in the literature.
- **`e` in line 5 on f49v.** It is half-size against the others and the shape cannot be read even at full resolution. It may be an unfinished or rubbed-off sign.
- **The copy of f49v in half resolution.** I do not know why the project had it small. If other folios of the herbal are in the same state (width 1500), the claims of earlier documents about what "cannot be recognized on the scan" may change for them.
- **The table `LINE` in `scripts/archive/analysis/glossary_f66r.py`** differs from the measurement by one line for signs 26 and 32. It has no influence on the main result, but the table should be corrected according to `data/f66r_sloupce.tsv`.
- **The strip on f69r.** The counts of strokes in the groups are uncertain by one, the inner end of the strip at the center is fused.
