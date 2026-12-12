# f57v as a drawing of a disc: what stands at which angle

> !! **High priority.** The page f57v has four concentric rings with writing, four figures and a centre; the second ring from the outside is a row of seventeen marks four times around, which is a candidate for the scale of a rotating aid. The measurement of the angles, however, shows that the rings are not aligned with one another: the marks stand against the words of the neighbouring rings as they would at any turn, and the four quadrants do not have the same words against the same mark.

![f57v, a drawing of the four rings with the transcription in Latin letters; every word at the angle where it stands on the scan, single signs in yellow, the row of seventeen numbered in each quadrant](../../images/cisla/f57v_prepis.svg)

The drawing is made by `scripts/f57v_drawing.py` from the angles in `data/f57v_prstence.tsv`; rare signs that the transcription cannot write by a letter are written in it by a number in angle brackets.

*An observation on the scan `data/scans/f57v.jpg` (3028 × 3769), 2 Oct 2026. It is a measurement, not an interpretation. Tables: `data/f57v_prstence.tsv` (every word and sign of all four rings with the angle of the beginning and end) and `data/f57v_polozky.tsv` (groups of single signs with a word after them). The bands are made by `scripts/figures/ring_strips.py`, run from the project root `uv run python scripts/figures/ring_strips.py`. Angles are in degrees, 0° is at the top of the page, increasing clockwise. The writing in all rings stands with its head outward and is read clockwise. What was measured earlier (shapes of marks, comparison with f49v and f66r) is in `docs/pozorovani/cisla.md` and `docs/pozorovani/rada_znacek.md` and is not repeated here.*

![f57v, four rings straightened into bands; four rows of 96°, in each row rings 1 to 4 under one another on a common angular axis, under each band the transcription and the measured extent of every word](../../images/cisla/f57v_pasy.jpg)

Each row of the picture is one quarter of the circle and starts 3° before the beginning of the first repetition of the row. What stands on the page at the same angle stands in the picture in the same column.

## Summary

1. **The circles are drawn with a compass from one point.** The eight circles have a common centre to within 3 points and a roundness of 2 to 5 points. The writing is inscribed into them by hand.
2. **The rings are not aligned with one another.** A mark of the second ring does not stand against one word. The distance of the marks from the beginnings of words is the same as at any turn of the rings (the share of equally good or better turns 43% for the first ring, 57% for the third, 99% for the fourth).
3. **The four quadrants do not have the same or similar words against the same mark.** The same word 0× of 102 pairs in both the first and third ring, the same beginning 13× and 13×, the same end 13× and 2×. With a shift of the quadrants by 1 to 16 places the same or more comes out.
4. **The marks of the second ring are written as text, not plotted onto divisions.** The gap between signs is steadier than the spacing of the centres, a wider sign takes more room, the first quadrant is stretched (98°) and the others compressed (89°, 85°, 89°). There are no dividing ticks, dots or pricks on the circumference.
5. **The only agreement between the rings:** the group of marks `o d` stands in both the first and third ring almost above each other (351° to 355° and 356° to 4°) and the group `s y` also (96° to 102° and 91° to 99°). Both pairs lie at the tenth to twelfth place of the row, once in the first and once in the second quadrant. In the third and fourth quadrant there is nothing like that.
6. **A mark of the beginning is there:** every ring has at its beginning a short transverse tick. The ticks do not lie on one ray, but slanted (307°, 304°, 302°, 296° from the outer ring inward).
7. **A pointer, an arrow or a difference in ink is not there.** Two stretched hands of the figures reach to the inner circle at the angles 37° and 215°, so just before the end of the first and third repetition of the row.

As a drawing of an aid where against a mark a word from the neighbouring ring is read, the page did not hold up. As a table of marks (a list of seventeen marks and a text next to it) it holds up still; the measurement does not decide about that.

## 1. The centre, radii and angles

I looked for the centre as the point at which the ink of the circles is sharpest in the radial profile, and then I fitted each circle separately.

| circle | radius (points) | centre (x, y) | deviation from the circle (points) | what it separates |
|---|---|---|---|---|
| 1 | 514 | 1728, 1461 | 2.5 | the inner edge of the fourth ring |
| 2 | 601 | 1728, 1460 | 2.6 | the outer edge of the fourth ring |
| 3 | 677 | 1728, 1461 | 3.0 | the inner edge of the third ring |
| 4 | 783 | 1728, 1459 | 3.3 | the outer edge of the third ring |
| 5 | 871 | 1726, 1459 | 3.3 | the inner edge of the second ring |
| 6 | 971 | 1728, 1458 | 4.3 | the outer edge of the second ring |
| 7 | 1069 | 1728, 1457 | 4.2 | the inner edge of the first ring |
| 8 | 1180 | 1730, 1456 | 4.7 | the outer edge of the first ring |

- The common centre is (1728, 1459). The centres of the individual circles differ from it by at most 3 points, that is 0.3% of the radius of the outer circle. One does not draw so exactly by hand; the circles are from a compass and from one prick.
- Between the rings with writing there are three empty bands (radii 601 to 677, 783 to 871, 971 to 1069), 76, 88 and 98 points wide. The rings with writing are 87, 106, 100 and 111 points wide.
- The page is thus eight circles, four written bands and three empty ones between them. The empty bands are almost as wide as the written ones.

The angles of all words and signs are in `data/f57v_prstence.tsv`: the first ring 54 pieces (the transcription has 47; seven uncertain spaces of the transcription are real gaps on the scan and I divided them), the second 68 marks, the third 31, the fourth 35. The angle of the beginning and end is the edge of the ink along the circumference, read from the straightened band with a step of 0.05°. One degree is 19.5 points in the first ring, 9.7 points in the fourth.

The earlier measurement of the beginnings of the row (307°, 46°, 137°, 221° in `cisla.md`) agrees with this to 1° to 2°: the mark `o` begins at 308.6°, 46.3°, 135.2° and 219.9°.

## 2. Alignment: what stands against each mark

For each of the 68 marks I take the angle of its centre and look for which word or sign overlaps it in the neighbouring ring. An asterisk means that the centre of the mark fell into a gap between words; the nearest word is given.

The place is written as the repetition and the order in the row (2.13 is the thirteenth place of the second repetition).

| place | mark | from | to | centre | first ring | third ring | fourth ring |
|---|---|---|---|---|---|---|---|
| 1.1 | `o` | 308.6° | 310.1° | 309.3° | `v` | `daiin` | `v`* |
| 1.2 | `l` | 312.9° | 314.7° | 313.8° | `sal` | `daiin` | `l` |
| 1.3 | `d` | 318.1° | 320.2° | 319.2° | `y`* | `otey` | `r`* |
| 1.4 | `r` | 323.8° | 325.8° | 324.8° | `soeos` | `otey` | `r` |
| 1.5 | `v` | 328.6° | 331.0° | 329.8° | `soeos` | `ofchey` | `m` |
| 1.6 | `x` | 333.9° | 337.1° | 335.5° | `vs` | `ofchey` | `m`* |
| 1.7 | `k` | 339.6° | 341.6° | 340.6° | `ar` | `ofchey` | `aiin` |
| 1.8 | `m` | 342.9° | 347.1° | 345.0° | `okees` | `shes` | `aiin` |
| 1.9 | `f` | 348.0° | 352.1° | 350.1° | `okees` | `shes` | `aiin`* |
| 1.10 | `@169;v` | 354.1° | 359.3° | 356.7° | `soefchees`* | `o` | `d` |
| 1.11 | `t` | 1.7° | 5.7° | 3.7° | `soefchees` | `d` | `@170;` |
| 1.12 | `r` | 8.8° | 11.6° | 10.2° | `g` | `okeeod` | `c` |
| 1.13 | `@170;` | 15.8° | 17.8° | 16.8° | `sos` | `okeeod` | `f` |
| 1.14 | `@171;` | 20.9° | 26.4° | 23.6° | `okey` | `l` | `s` |
| 1.15 | `y` | 28.4° | 30.7° | 29.6° | `defo`* | `o`* | `y`* |
| 1.16 | `I` | 33.6° | 37.1° | 35.4° | `defo`* | `lkeeol` | `l` |
| 1.17 | `@172;` | 40.2° | 43.1° | 41.7° | `o` | `lkeeol` | `l`* |
| 2.1 | `o` | 46.2° | 48.1° | 47.2° | `rkedam` | `lkeeol`* | `k` |
| 2.2 | `l` | 50.5° | 52.5° | 51.5° | `rkedam` | `dkedar` | `x`* |
| 2.3 | `d` | 55.9° | 57.8° | 56.8° | `sh` | `dkedar` | `x` |
| 2.4 | `r` | 60.0° | 62.2° | 61.1° | `ofol`* | `dkedar` | `l` |
| 2.5 | `v` | 64.0° | 66.3° | 65.2° | `ofol` | `dkedar`* | `l`* |
| 2.6 | `x` | 69.7° | 72.3° | 71.0° | `sar` | `yf` | `r` |
| 2.7 | `k` | 74.8° | 77.4° | 76.1° | `sar`* | `yf`* | `@171;` |
| 2.8 | `m` | 77.4° | 81.5° | 79.5° | `ddal` | `aros` | `@171;` |
| 2.9 | `f` | 82.2° | 87.7° | 85.0° | `ddal` | `aros` | `@171;` |
| 2.10 | `@169;v` | 88.2° | 92.4° | 90.3° | `yty` | `s`* | `ar` |
| 2.11 | `t` | 93.5° | 97.0° | 95.3° | `yty`* | `y`* | `ar`* |
| 2.12 | `r` | 98.7° | 101.5° | 100.1° | `y`* | `y`* | `o` |
| 2.13 | `@170;` | 103.7° | 108.8° | 106.2° | `daiir` | `chedaiin` | `r` |
| 2.14 | `@171;` | 110.8° | 117.7° | 114.2° | `otey` | `chedaiin` | `a` |
| 2.15 | `y` | 119.9° | 122.0° | 121.0° | `otey`* | `chedaiin`* | `t` |
| 2.16 | `c` | 125.1° | 127.7° | 126.4° | `dshdy` | `k` | `l`* |
| 2.17 | `@172;` | 129.8° | 133.0° | 131.4° | `dshdy`* | `eeety` | `l`* |
| 3.1 | `o` | 135.2° | 137.3° | 136.3° | `dkals` | `eeety` | `s` |
| 3.2 | `l` | 139.2° | 141.9° | 140.6° | `dkals` | `eeety` | `s`* |
| 3.3 | `d` | 145.2° | 147.1° | 146.2° | `oty` | `x`* | `d` |
| 3.4 | `r` | 149.7° | 151.9° | 150.8° | `pchchy` | `x`* | `y`* |
| 3.5 | `v` | 153.7° | 156.3° | 155.0° | `pchchy` | `deeodal` | `y`* |
| 3.6 | `x` | 158.6° | 162.1° | 160.3° | `a` | `deeodal` | `dar`* |
| 3.7 | `k` | 164.3° | 167.4° | 165.9° | `opaiin`* | `deeodal` | `dar` |
| 3.8 | `m` | 167.5° | 171.9° | 169.7° | `opaiin` | `deeodal`* | `dar` |
| 3.9 | `p` | 172.7° | 177.8° | 175.2° | `opaiin`* | `vo` | `teodar` |
| 3.10 | `@169;v` | 178.3° | 183.1° | 180.7° | `dal`* | `tchor`* | `teodar` |
| 3.11 | `t` | 184.2° | 188.4° | 186.3° | `karody` | `tchor` | `teodar` |
| 3.12 | `r` | 189.5° | 191.8° | 190.7° | `karody` | `tchor` | `teodar` |
| 3.13 | `@170;` | 194.2° | 196.6° | 195.4° | `v`* | `tchor` | `teodar` |
| 3.14 | `@171;` | 197.8° | 204.2° | 200.9° | `r`* | `ch'` | `otodal`* |
| 3.15 | `y` | 206.2° | 208.0° | 207.1° | `okeey` | `kedar`* | `otodal` |
| 3.16 | `c` | 209.6° | 212.4° | 211.0° | `daram`* | `kedar` | `otodal` |
| 3.17 | `@172;` | 215.2° | 218.4° | 216.8° | `daram` | `kedar` | `otodal` |
| 4.1 | `o` | 219.8° | 221.7° | 220.8° | `daram`* | `kedar`* | `otodal` |
| 4.2 | `l` | 222.3° | 224.2° | 223.2° | `qokar` | `dal`* | `otodal` |
| 4.3 | `d` | 225.3° | 228.0° | 226.7° | `qokar` | `dal` | `sheky`* |
| 4.4 | `r` | 229.9° | 232.6° | 231.2° | `qokar` | `dal`* | `sheky` |
| 4.5 | `v` | 234.3° | 236.7° | 235.5° | `okal` | `@172;` | `sheky` |
| 4.6 | `x` | 237.8° | 241.1° | 239.4° | `okal`* | `@172;`* | `sheky` |
| 4.7 | `k` | 242.7° | 246.0° | 244.3° | `okal` | `daiin` | `sheky`* |
| 4.8 | `m` | 247.2° | 249.7° | 248.4° | `d` | `daiin` | `oteeody`* |
| 4.9 | `p` | 251.8° | 257.9° | 254.9° | `l` | `aiin`* | `oteeody` |
| 4.10 | `@169;v` | 258.2° | 263.1° | 260.6° | `shkeal` | `aiin` | `oteeody` |
| 4.11 | `t` | 264.4° | 269.2° | 266.8° | `shkeal` | `otal`* | `oteeody` |
| 4.12 | `r` | 272.2° | 274.6° | 273.4° | `dy`* | `otal` | `x` |
| 4.13 | `@170;` | 277.0° | 280.1° | 278.6° | `das` | `otal`* | `x`* |
| 4.14 | `@171;` | 281.2° | 287.9° | 284.6° | `k`* | `daro` | `l` |
| 4.15 | `y` | 289.9° | 291.9° | 290.9° | `sher` | `v`* | `l`* |
| 4.16 | `c` | 293.0° | 296.0° | 294.5° | `sher` | `v` | `o`* |
| 4.17 | `@172;` | 297.3° | 300.0° | 298.6° | `s` | `v`* | `o`* |

**The alignment is not regular.**

| | first ring | third ring | fourth ring |
|---|---|---|---|
| pieces in the ring | 54 | 31 | 35 |
| marks whose centre fell into a gap | 20 of 68 | 22 of 68 | 23 of 68 |
| pieces against which no mark stands | 9 | 0 | 1 |
| pieces against which exactly one stands | 25 | 9 | 15 |
| pieces against which two stand | 17 | 11 | 12 |
| pieces against which three or more stand | 3 | 11 | 7 |
| average distance of the centre of a mark from the nearest beginning of a word | 1.96° | 3.33° | 3.67° |
| the same at any turn of the ring (average over 1440 turns) | 1.98° | 3.32° | 3.37° |
| share of turns where the distance is the same or smaller | 43% | 57% | 99% |

- If a ring were a table "mark → word", one word would stand against each mark and its beginning would lie at the mark. It does not: a third of the marks point into a gap, the words of the first ring are denser than the marks (54 against 68, but irregularly) and the words of the third ring sparser (31).
- A control by turning: I leave the ring as it is and turn it relative to the marks by 0.25° to 359.75°. The real position is not better than the average turn in any ring. The measurement to the centres of words comes out the same (83%, 21%, 81%).
- Only single signs: the 21 single signs of the first ring are on average 1.43° from the nearest mark (at a turn 1.39°), the 11 signs of the third 1.00° (1.39°; share of equally good turns 9%), the 28 signs of the fourth 1.28° (1.39°; 25%). The third ring is on the edge, but 9% for eleven signs is not a finding.

## 3. Four quadrants: the same mark, the same word?

For each of the seventeen places of the row the four words that stand against it in the four repetitions.

![f57v, four repetitions of the row; red ticks mark the beginnings of the quadrants](../../images/cisla/f57v_ctvrtiny.jpg)

**First ring (outside):**

| place | mark | 1st repetition | 2nd repetition | 3rd repetition | 4th repetition |
|---|---|---|---|---|---|
| 1 | `o` | `v` | `rkedam` | `dkals` | `daram` |
| 2 | `l` | `sal` | `rkedam` | `dkals` | `qokar` |
| 3 | `d` | `y` | `sh` | `oty` | `qokar` |
| 4 | `r` | `soeos` | `ofol` | `pchchy` | `qokar` |
| 5 | `v` | `soeos` | `ofol` | `pchchy` | `okal` |
| 6 | `x` | `vs` | `sar` | `a` | `okal` |
| 7 | `k` | `ar` | `sar` | `opaiin` | `okal` |
| 8 | `m` | `okees` | `ddal` | `opaiin` | `d` |
| 9 | `p` | `okees` | `ddal` | `opaiin` | `l` |
| 10 | `@169;v` | `soefchees` | `yty` | `dal` | `shkeal` |
| 11 | `t` | `soefchees` | `yty` | `karody` | `shkeal` |
| 12 | `r` | `g` | `y` | `karody` | `dy` |
| 13 | `@170;` | `sos` | `daiir` | `v` | `das` |
| 14 | `@171;` | `okey` | `otey` | `r` | `k` |
| 15 | `y` | `defo` | `otey` | `okeey` | `sher` |
| 16 | `c` | `defo` | `dshdy` | `daram` | `sher` |
| 17 | `@172;` | `o` | `dshdy` | `daram` | `s` |

**Third ring (inside):**

| place | mark | 1st repetition | 2nd repetition | 3rd repetition | 4th repetition |
|---|---|---|---|---|---|
| 1 | `o` | `daiin` | `lkeeol` | `eeety` | `kedar` |
| 2 | `l` | `daiin` | `dkedar` | `eeety` | `dal` |
| 3 | `d` | `otey` | `dkedar` | `x` | `dal` |
| 4 | `r` | `otey` | `dkedar` | `x` | `dal` |
| 5 | `v` | `ofchey` | `dkedar` | `deeodal` | `@172;` |
| 6 | `x` | `ofchey` | `yf` | `deeodal` | `@172;` |
| 7 | `k` | `ofchey` | `yf` | `deeodal` | `daiin` |
| 8 | `m` | `shes` | `aros` | `deeodal` | `daiin` |
| 9 | `p` | `shes` | `aros` | `vo` | `aiin` |
| 10 | `@169;v` | `o` | `s` | `tchor` | `aiin` |
| 11 | `t` | `d` | `y` | `tchor` | `otal` |
| 12 | `r` | `okeeod` | `y` | `tchor` | `otal` |
| 13 | `@170;` | `okeeod` | `chedaiin` | `tchor` | `otal` |
| 14 | `@171;` | `l` | `chedaiin` | `ch'` | `daro` |
| 15 | `y` | `o` | `chedaiin` | `kedar` | `v` |
| 16 | `c` | `lkeeol` | `k` | `kedar` | `v` |
| 17 | `@172;` | `lkeeol` | `eeety` | `kedar` | `v` |

I count the agreements over all six pairs of quadrants and seventeen places, that is 102 pairs of words. The control: the quadrants shifted relative to each other by 1 to 16 places, so that words from different marks stand against each other.

| | the same word | the same first sign | the same last sign |
|---|---|---|---|
| first ring, no shift | **0** | **13** | **13** |
| first ring, shifts 1 to 16: average (range) | 0.25 (0 to 1) | 13.1 (9 to 17) | 12.0 (6 to 17) |
| third ring, no shift | **0** | **13** | **2** |
| third ring, shifts 1 to 16: average (range) | 0.7 (0 to 3) | 8.9 (4 to 19) | 10.8 (5 to 16) |

All shifts (the number of agreements of 102; order: the same word / the same first sign / the same last sign):

| shift | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| first ring | 0/13/13 | 1/16/17 | 1/17/14 | 0/14/9 | 0/10/7 | 0/9/11 | 0/9/13 | 0/13/15 | 0/13/16 | 1/14/14 | 0/16/6 | 0/13/7 | 1/14/13 | 0/14/13 | 0/13/16 | 0/13/13 | 0/11/8 |
| third ring | 0/13/2 | 3/19/6 | 3/17/6 | 1/14/5 | 0/10/8 | 1/9/13 | 2/11/15 | 1/7/16 | 0/7/14 | 0/6/8 | 0/4/8 | 0/4/14 | 0/5/16 | 0/7/16 | 0/7/13 | 0/6/7 | 0/9/7 |

- **There is no agreement.** Without a shift no more agreements come out than with one. In the first ring it is exactly the average of the shifts. In the third the same beginning is somewhat above the average (13 against 8.9, but shifts 1 to 3 give 14 to 19) and the same end far below it (2 against 10.8).
- The agreements in the beginning are made by most words starting with `o`, `d` or `s`; that is not a property of the alignment.
- "The same word" at a shift arises mainly by one long word lying across the boundary of quadrants and standing against the marks of two repetitions (`eeety` against 2.17 and 3.1; `kedar` against 3.15 to 4.1). It is the same word on the page, not a repetition.
- The four repetitions of the row thus do not carry four repetitions of the text. The text of the first and third ring runs around as a continuous line.

## 4. The fourth ring

On the scan I read 35 pieces: `o v l r m aiin d @170; c f s y l k x l r @171; ar o r a t l s d y dar teodar otodal sheky oteeody x s l`. There are 28 single signs, 7 words (`aiin`, `ar`, `dar`, `teodar`, `otodal`, `sheky`, `oteeody`). The last five words stand one after another between 161° and 269° and take up almost the whole third and fourth quadrant; the single signs are in the first and second quadrant and then three at the end.

![f57v, single signs of the fourth ring on the scan](../../images/cisla/f57v_ctvrty_prstenec.jpg)

- **There is no repeated row in it.** The only pair that returns is `l r` (twice; the third time `l` and a sign that the transcription reads `s` or `r`). No triple repeats.
- **The order of the second ring does not hold.** The places of its signs in the row of seventeen are 1, 5, 2, 4, 8, 3, 13, 16, 9, 15, 2, 7, 6, 2, 4, 14, 1, 4, 11, 2, 3, 15, 6, 2. The longest piece in ascending order has three signs.
- **The stock of signs is the same.** Of the 28 single signs 24 also stand in the second ring, including the rare `@170;`, `@171;`, `x`, `v`, `c`. Outside the stock are `s` (three times; the transcription hesitates between `s` and `r`) and `a`.
- **It does not stand against the marks of the second ring.** The centre of a sign of the fourth ring is on average 1.28° from the centre of the nearest mark; at any turn 1.39° (share of equally good turns 25%). The same sign stands above each other four times of 35 (`l` at 315°, `r` at 323°, `y` at 31°, `d` at 146°); with seventeen marks that is the number chance gives.
- The fourth ring is sparser in the first half than the second: 27 pieces in the first 215° give a spacing of 8.0°, the second ring has 5.3°. So one sign cannot stand against one mark.

## 5. Spacing of the marks, auxiliary lines, the beginning

Spacings of the centres of neighbouring marks of the second ring, by quadrants:

| repetition | beginning `o` | spacings of centres (°) | average | whole section |
|---|---|---|---|---|
| 1 | 308.6° | 4.5 5.3 5.6 5.0 5.7 5.1 4.4 5.1 6.6 7.0 6.5 6.6 6.8 5.9 5.8 6.3 5.5 | 5.77° | 97.8° |
| 2 | 46.3° | 4.3 5.3 4.3 4.0 5.8 5.1 3.4 5.5 5.4 5.0 4.8 6.1 8.0 6.7 5.5 5.0 4.8 | 5.27° | 89.1° |
| 3 | 135.2° | 4.3 5.6 4.6 4.2 5.3 5.6 3.8 5.5 5.5 5.6 4.3 4.7 5.6 6.2 3.9 5.8 3.9 | 5.03° | 84.5° |
| 4 | 219.9° | 2.5 3.4 4.6 4.2 3.9 4.9 4.1 6.4 5.7 6.2 6.6 5.2 6.0 6.4 3.6 4.1 10.7 | 4.87° | 88.6° |

- **It is not even.** With 68 equal divisions the spacing would be 5.29°. The real one fluctuates from 2.5° to 8.0° (standard deviation 1.0°; the last spacing of 10.7° is the gap before the beginning). The centres of the marks deviate from a regular grid by up to 9.6° (mean deviation 4.4°), so by almost two divisions.
- **The spacing is determined by the width of a sign.** Wide signs (`p` 4.1° to 6.1°, `@169;v` 4.2° to 5.2°, `@171;` 5.6° to 7.0°) have a larger spacing around them, narrow ones (`o` 1.6° to 2.2°, `y`, `d`) a smaller one; the correlation of the spacing with the width of the neighbouring signs is 0.59. The gap between the edges of signs fluctuates less than the spacing of centres (deviation 0.93° against 1.02° at an average of 2.0° against 5.2°). That is what writing sign after sign with an estimated gap looks like, not plotting onto pre-measured divisions.
- **The density changes by quadrants.** The first repetition is stretched (average gap 2.7°), the others are denser (1.9°, 1.7°, 1.5°) and the fourth starts tightest (spacings of 2.5° and 3.4°). At the end, nevertheless, 8.6° of free room remained before the beginning. The scribe thus started broadly, then economized and in the end had room left over.
- **The boundaries of the quadrants are not at 90°.** The beginnings are 97.8°, 89.1°, 84.5° and 88.6° apart. If the quadrants were measured out, they would be the same.
- **I see no dividing ticks, dots or pricks on the circumference.** In the empty bands between the rings there is nothing. In the second ring there are dots only as a part of the sign `@170;` (two dots above a hook). There are no auxiliary rays from the centre.

**The mark of the beginning:**

![f57v, the place of the beginning straightened into a band, 284° to 316°, all four rings under one another; at the beginning of each ring a short transverse tick](../../images/cisla/f57v_zacatek.jpg)

| ring | tick at the angle | the first piece after it | gap between the end and the beginning of the text |
|---|---|---|---|
| 1 | 307.3° (thin, across the whole band) | `v` at 308.3° | 2.2° |
| 2 | 303.5° to 304° (pale, vertical) | `o` at 308.6° | 8.6° |
| 3 | 301° to 303° (slanted, darker) | `daiin` at 305.7° | 10.1° |
| 4 | 296° to 297° (short, by the outer circle) | `o` at 298.9° | 10.5° |

Each ring has its own tick and they do not lie on one ray: they go slanted, from 307° outside to 296° inside. It is a separation of the end and the beginning of a line, as the scribe makes also in other circular texts of the manuscript, not a score line for setting. Outside the circle at the beginning of the first ring stands the word `dairal` (locus `f57v.1`).

## 6. The centre and the figures

![f57v, the centre of the circle with an angular scale of 10°; the red small ring in the middle is the computed centre of the circles](../../images/cisla/f57v_stred.jpg)

**The centre.** In the middle is an outline with eight lobes and in it a small ring (diameter about 40 points) with a dot. The dot lies at (1741, 1443), so 21 points to the upper right of the computed centre of the circles. The centre of the circles falls on the lower left edge of the small ring, not on the dot. So the dot is not the prick of a compass; whether the prick is under the line of the small ring I cannot tell from the scan.

**The figures.** The position of the head and hands (angle and distance from the centre in points; the inner circle has a radius of 514):

| figure | head | one hand | the other hand |
|---|---|---|---|
| upper (from behind, ruffled hair) | 12°, 250 | stretched to the right, palm at 37°, radius 464, fingers just under the inner circle | hanging, palm at 310°, radius 248, fingers down |
| right (in profile) | 95°, 350 | holds a round object at 119°, radius 257 | not visible; from the head a thin line leads to the circle at 78° |
| lower (in profile, long hair) | 178°, 340 | raised, palm at 137°, radius 276, fingers to the centre | stretched to the left, palm at 215°, radius 463, fingers to the circle |
| left (face up) | 273°, 380 | stretched down, palm at 236°, radius 367 | not visible |

- **Two hands reach to the inner circle:** the upper figure at 37° and the lower at 215°. In the fourth ring above them are the sign `l` (35° to 41°) and the word `otodal` (203° to 224°). In the second ring at 34° to 43° are the sixteenth and seventeenth place of the first repetition and at 215° to 218° the seventeenth place of the third repetition. Both hands thus point 3° to 6° before the end of a repetition of the row, and they are exactly opposite each other (178° apart). The right and left figure have no such hand. Two agreements of two are little; with a window of 8° around the boundary such a pair comes out by chance in about 3% of cases, and I looked for it only after looking at the picture.
- **No hand reaches to the second ring** or across the inner circle. Nothing in the hands looks like a pointer; the object in the hand of the right figure is round, without a stem.

**[The eight inscriptions](../popisky/f57v.md)** are of two kinds and in the transcription this corresponds to the marks `@Ro` and `@L0`:

| inscription | locus | position | direction | what it points to |
|---|---|---|---|---|
| `ara?arar` | f57v.11 | 57°, radius 126 to 337 | a ray from the centre | the second ring: `d` (2.3) at 56° to 58°; the first: `sh`; the fourth: `x` |
| `okeely` | f57v.12 | 135°, radius 105 to 235 | a ray from the centre | ends at the raised hand of the lower figure (137°) and at the object of the right figure; the second ring: `o` (3.1) at 135° to 137° |
| `ocfhor okear` | f57v.13 | 217° to 232°, radius 100 to 356 | a ray from the centre | ends at the hand of the left figure (236°); the second ring: `d`, `r` (4.3, 4.4) |
| `ark[a:o]ldy` | f57v.10 | 330° to 338°, radius 119 to 262 | a ray from the centre, pale | ends at the hanging hand of the upper figure (310°); the second ring: `v`, `x` (1.5, 1.6) |
| `otodara[g:m]` | f57v.6 | 43° to 72°, radius 450 to 475 | along the circumference, inside the inner circle | starts at the stretched hand of the upper figure |
| `oparairdly` | f57v.7 | 124° to 156°, radius 440 to 460 | along the circumference | between the right and lower figure |
| `olkeedal` | f57v.8 | 196° to 226°, radius 385 to 395 | along the circumference | above the stretched hand of the lower figure |
| `otardaly` | f57v.9 | 255° to 306°, radius 220 to 270 | along the circumference | at the head of the left figure |

- The ray-like inscriptions are four, not eight; the other four run along the circumference. The assignment of loci to inscriptions is by the length and shape of the words and for `ark[a:o]ldy` by elimination.
- The rays lie on the diagonals (57°, 135°, 225°, 334°), in the gaps between the figures. The boundaries of the repetitions of the row are at 45°, 134°, 219° and 304°. Two rays hit the boundary (135° and 225° with a deviation of 1° and 6°), two do not (57° is 12° farther, 334° by 30°). **They are not aimed at particular marks:** each time it is a different place of the row (2.3, 3.1, 4.3 to 4.4, 1.5 to 1.6).
- Three of the four rays end at the hand of one of the figures. They look like labels of hands or figures, not like pointers pointing at a scale.

## 7. Instructions for use?

- **An arrow or a pointer:** nothing. No line leads from the centre to the rings, no sign protrudes across a circle outward or inward so as to point to the neighbouring ring. The long lower stroke of the sign `m` in the fourth ring (324° to 334°) merges with the arm of the upper figure; it is a contact of two lines, not a mark.
- **"Start here":** the transverse ticks at the beginning of every ring (point 5) and the word `dairal` outside the circle at 300° to 305°. The ticks are not aligned, so a common starting ray is missing.
- **Ink:** there is no difference between the rings. The darkness of the darkest tenth of the ink (by how much it is darker than the parchment around, in grey levels): first ring 86, second 83, third 78, fourth 80. By quadrants it fluctuates more than between the rings (first ring 96, 87, 74, 77; second 82, 88, 87, 73), and in all rings in the same direction: the lower left part of the circle is paler. It is a state of the page, not a second ink. The circles are thinner and paler than the writing, as is usual with a compass with a pen.
- **The size and weight of the marks:** the marks of the second ring are not written differently from the writing next to them. They are 23 to 90 points high (average 57), the words of the first ring 41 to 102 (average 84), darkness 76 against 82.
- **Rotating parts:** nothing on the page suggests that any ring should rotate (no cutout, window, tab, axis). The empty bands between the rings are the only thing that would suit a division into discs; equally well they are just ruled lines.

## 8. The items "marks → word" in the first and third ring

In the first and third ring there stand single signs, one to three, and a word after them. The items are in `data/f57v_polozky.tsv`; the column `zdroj` says whether the item is from the transcription or whether I add it by the scan (the transcription has an uncertain space there).

| ring | marks | word | marks from | word to | starts with the first mark | ends with the last | marks of the row at the marks | marks of the row at the word | source |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `v` | `saly` | 308.2° | 321.0° | no | no | 1.1 `o` | 1.2 `l`, 1.3 `d` | transcription |
| 1 | `o d` | `soefchees` | 351.2° | 5.6° | no | no | gap | 1.11 `t` | transcription |
| 1 | `f o` | `rkedam` | 37.0° | 52.5° | no | no | 1.17 `@172;` | 2.1 `o`, 2.2 `l` | transcription |
| 1 | `sh` | `ofol` | 55.4° | 67.2° | no | no | 2.3 `d` | 2.5 `v` | transcription |
| 1 | `s y` | `daiir` | 96.2° | 111.6° | no | no | 2.12 `r` | 2.13 `@170;` | transcription |
| 1 | `a r` | `opaiin` | 158.6° | 174.7° | no | no | 3.6 `x` | 3.8 `m` | transcription |
| 1 | `d o l` | `shkeal` | 248.2° | 268.1° | no | yes | 4.8 `m`, 4.9 `p` | 4.10 `@169;v`, 4.11 `t` | transcription |
| 1 | `o k` | `sher` | 281.6° | 295.9° | no | no | 4.14 `@171;` | 4.15 `y`, 4.16 `c` | transcription |
| 3 | `o d` | `okeeod` | 355.6° | 20.1° | yes | yes | 1.10 `@169;v`, 1.11 `t` | 1.12 `r`, 1.13 `@170;` | transcription |
| 3 | `l o` | `lkeeol` | 21.7° | 45.9° | yes | no | 1.14 `@171;` | 1.16 `I`, 1.17 `@172;` | transcription |
| 3 | `s y` | `chedaiin` | 90.8° | 120.0° | no | no | 2.11 `t` | 2.13 `@170;`, 2.14 `@171;` | transcription |
| 3 | `k` | `eeety` | 124.2° | 141.6° | no | no | 2.16 `c` | 2.17 `@172;`, 3.1 `o`, 3.2 `l` | transcription |
| 3 | `x` | `deeodal` | 146.8° | 169.1° | no | no | gap | 3.5 `v`, 3.6 `x`, 3.7 `k` | transcription |
| 3 | `ch'` | `kedar` | 198.9° | 220.3° | no | no | 3.14 `@171;` | 3.16 `c`, 3.17 `@172;` | transcription |
| 3 | `@172;` | `daiin` | 233.2° | 253.3° | no | no | 4.5 `v` | 4.7 `k`, 4.8 `m` | transcription |
| 1 | `y` | `soeos` | 319.2° | 330.8° | no | no | gap | 1.4 `r`, 1.5 `v` | scan |
| 1 | `l g` | `sos` | 6.0° | 20.5° | no | no | 1.12 `r` | 1.13 `@170;` | scan |
| 1 | `v r` | `okeey` | 195.5° | 209.3° | no | no | gap | 3.15 `y` | scan |
| 1 | `s` | `aiin` | 297.6° | 306.1° | no | no | 4.17 `@172;` | gap | scan |
| 3 | `v` | `daiin` | 292.4° | 314.8° | no | no | 4.16 `c` | 1.1 `o`, 1.2 `l` | scan |

**(a) Are the signs really separate?** Yes. Inside words the gaps between letters are up to 0.6°. The gaps around single signs are the same as the gaps between words:

| | first ring | third ring | fourth ring |
|---|---|---|---|
| gap at a single sign, average | 1.78° (35 points) | 3.57° (45 points) | 3.29° (32 points) |
| gap between two words, average | 2.18° (43 points) | 2.79° (36 points) | 4.37° (43 points) |
| height of single signs, average | 67 points | 60 points | 54 points |
| height of words, average | 84 points | 72 points | 64 points |
| darkness of single signs | 82 | 81 | 79 |
| darkness of words | 82 | 75 | 70 |

- It is not the reading of the transcriber, the gaps are on the scan. Three places are tight: `f` and `o` before `rkedam` (gap 0.3°, it could be the word `fo`), `l` right after `soefchees` (0.35°) and `s` before `aiin` (0.15°, most likely one word `saiin`).
- Otherwise they are not written differently. Single signs are lower than words only because a word almost always has at least one tall letter. They are not darker in the first ring at all, in the third and fourth by 6 to 9 grey levels, which is within the fluctuation from word to word.
- The transcription writes `yf` in the third ring as one word; on the scan there is a gap of 1.3° between `y` and `f`, so they can be two single signs before `aros`. The word `vo` at 173° to 179° is on the scan three small strokes with gaps and may also be single signs.

**(b) Do items with the same marks stand above each other?**

![f57v, the first to third ring at 343° to 25° and at 83° to 125°: at the top the marks o d in both the first and third ring, at the bottom the marks s y in both the first and third ring](../../images/cisla/f57v_od_sy.jpg)

| group | first ring | third ring | shift | the second ring between them |
|---|---|---|---|---|
| `o d` | 351.3° to 355.5°, then `soefchees` | 355.6° to 4.0°, then `okeeod` | 4.4° | 1.10 `@169;v`, 1.11 `t` |
| `s y` | 96.3° to 101.9°, then `daiir` | 90.9° to 99.0°, then `chedaiin` | 5.4° | 2.11 `t`, 2.12 `r` |
| `v` | 308.3° to 310.1° (the first sign of the ring) | 292.4° to 295.6° (the last sign of the ring) | 15.9° | at the beginning |

- **Yes, both multi-sign groups that the first and third ring have in common stand almost above each other**, with a shift of 4° and 5°. In addition both lie at the same place of the row (tenth to twelfth), once in the first and once in the second repetition: from the beginning of their repetition they are 43° and 50° away (first ring) and 47° and 45° (third ring).
- By chance two given pairs would both stand within 6° of each other about once in a thousand. I looked for it, however, only on the instruction that the groups are the same, so take that number loosely. It is the strongest link between the rings that the page has.
- In the third and fourth repetition at the same place of the row there is nothing like that (the first ring has the words `dal`, `karody` and `shkeal` there; the third `vo`, `tchor` and `aiin`).
- **Generally no.** Of the eight groups of marks of the third ring four have some group of the first ring within 7° (`o d`, `s y`, `ch'` under `v r`, `v` at `s`), four have it 13° to 35° away. With twelve groups in the first ring about three of eight would come out by chance.

**(c) Which marks of the second ring stand at the items?** They are in the columns "marks of the row at the marks" and "marks of the row at the word" in the table above. There is no rule in it: the group of marks of an item stands each time at a different place of the row (1, 3, 5, 6, 8 to 9, 10 to 11, 12, 14, 16, 17) and never at a mark of the same shape. Four groups of twenty point into a gap between marks.

**(d) Does the word start with the first mark of the group and end with the last?**

| | starts with the first mark | ends with the last mark | both |
|---|---|---|---|
| 15 items from the transcription | 2 (`okeeod`, `lkeeol`) | 2 (`okeeod`, `shkeal`) | 1 (`okeeod`) |
| the same, words shuffled among the items (average of 100,000) | 1.40 | 0.86 | 0.33 |
| share of shufflings with the same or higher count | 42% | 21% | 30% |
| 20 items (with those by the scan) | 2 | 2 | 1 |
| the same shuffled | 1.75 | 1.20 | 0.40 |
| share of shufflings with the same or higher count | 54% | 34% | 34% |

- **It does not hold.** `[o][d] okeeod` is the only item where it fits entirely, and `[l][o] lkeeol` fits half (it starts with `l`, ends with `ol`, so both marks in the reverse order at the end). Both stand right after each other in the third ring at 356° to 46°. The other thirteen items from the transcription do not have the link and shuffling gives the same number of agreements in 21% to 42% of cases.
- Those two items next to each other are nevertheless conspicuous: two six-sign words of the same construction (`okeeod`, `lkeeol`), each introduced by a pair of marks from which its edge is composed. On one page that cannot be separated from chance.

## What I am not sure about

- **The angles of the edges of weak signs.** The sixteenth and seventeenth place of the row in the third and fourth repetition (`c` at 210° and 294°, `@172;` at 298°) are so pale that the automatic search for ink found only a piece; I gave the extent by eye with an error of about 1°. The other edges have an error within 0.3°.
- **The division into words.** Where the transcription writes an uncertain space, I went by the scan. The boundaries of `k` and `m` in the second repetition (75° to 82°) and of `r` and `m` in the fourth ring (321° to 335°) are an estimate, because the long stroke of `m` runs in under the neighbouring sign.
- **"Against a mark" is a choice.** I take the centre of the mark and the word that overlaps it. Other rules (the beginning of the mark, the largest overlap) give a different word for marks in a gap. The conclusion of points 2 and 3 does not stand on this, because the control by turning and shifting uses the same rule.
- **The pairs `o d` and `s y` above each other.** It is an observation after a hint, on two cases. I cannot say whether it is a remnant of an alignment that the scribe did not keep elsewhere, or chance.
- **The hands at 37° and 215°.** Two hands, two agreements with the end of a repetition, searched for after looking. The pale hand of the lower figure is hard to see on the scan and I know its position with an error of about 3°.
- **The assignment of loci f57v.6 to f57v.13 to inscriptions** I did by the look of the words on the scan, not by the coordinates in the transcription. For the pale `ark[a:o]ldy` the legibility is not enough.
- **The prick of the compass.** The scan is a JPEG and has noise in the centre; a prick under the line of the central small ring would not be visible.
- **The scale in points.** The dimensions are in points of the scan; I did not convert to millimetres.
- **The darkness of ink** I measure as a difference against the blurred surroundings; the green show-through from the other side of the folio distorts it in the fourth ring and in the lower left part of the circle by several grey levels.
