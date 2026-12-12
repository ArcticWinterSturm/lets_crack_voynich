# Repeated labels by eye: does the same word stand at the same thing?

Written 4 Oct 2026. Question from RemoteFox: the same word stands as a label at drawings on different pages ([`SIFRA.md`, section Popisky](../archiv/SIFRA_2026-10-13.md#popisky)). Either those words are general, or the cipher gives the same spelling to different things depending on the page. Earlier I compared by eye only plant pieces ([19 pairs](ocima_kontroly.md#1-jsou-si-kusy-rostlin-se-stejnym-popiskem-podobne)). Here is a pass through all 121 words that are a label more than once. The pictures are in `images/popisky_opakovane/`, made by `scripts/figures/label_crops.py`.

## In brief

- **I looked at all 121 repeated words, 357 occurrences.** For 331 I saw a crop from the scan. Without a rectangle in `data/labels` there are 26: eight on f66r I saw at least on the whole page, 18 I did not see (12 of them on rosettes). Eleven occurrences do not stand at a drawing at all (the column of words on f66r, the corner text of rosettes).
- **At completely different things stand 75 words of 121 (62 %).** Of the 45 words that are a label at least three times it is 39 (87 %). The more often a word returns as a label, the more surely it stands at different things: of 19 words with five or more occurrences 16 stand at three or four different kinds of things, two at two (`okal`, `okeody`) and one at one (`okaly`).
- **At the same kind of thing stand 28 words, "similar" are 4, cannot be told for 14.** "The same thing" did not come out for any whole word; the only such pair is `dar` on the recto and verso of folio 99 (the same dark red root).
- **Of the 28 words "the same kind", 17 are only in the zodiac,** where almost all labels are at figures, so it says nothing. A further 5 stand at a naked woman in the zodiac and in the baths (`okaly`, `okaldy`, `oty`, `okolshy`, `ory`), 3 at roots in the pharmaceutical section (`otoldy`, `otoky`, `chor`; the roots are not similar to each other), 1 at a star (`dchol`) and 2 are pairs from one page (`dair`, `daldy`).
- **Against chance it is a weak excess.** By kinds from the transcription, 36 words stand at one kind, after shuffling the words among all labels 21.4 ± 3.9. Only for words on two or more pages 27 against 18.7 ± 3.7. But the shuffle does not keep the preference of the page and of the section, so the excess may be just that.
- **On one page the same word stands at two differently looking things:** `oky` on f99r (a red-brown hanging root and a yellow root with a fan of spikes), `okeody` on f102v1 (two neighbouring, different roots), `daldy` and `dal` on f75v (each time two different women of the same row). A key by page does not explain this, because the page is the same.
- **Pairs "the same word, completely different thing, different pages" number 275** for 70 words, on 179 pairs of pages. Most often figure × plant piece (79), figure × rosette (42), figure × diagram band (35), figure × water (29).

## How I went about it

- The script took every word of three or more signs that is a label at least twice (the same selection as `docs/popisky/SLOVA.md`, raw transcription, nothing merged), and for each occurrence cut out a square of the scan around the rectangle from `data/labels/<stránka>.json`. The side of the square is 3.6 times the label, at least 760 points of the scan. The label is in a red frame, under the crop is a thumbnail of the whole scan with the position, the locus and the number of the label as in `docs/popisky/<stránka>.md`.
- I looked at every composed picture and wrote down what is drawn at the label. I had the transcription before my eyes while doing so (the kind of locus is in the tile), so the judging is not blind.
- The kinds of things as I write them in the table:

| kind | what it is | occurrences |
|---|---|---|
| zodiac, naked | a naked figure in the zodiac circle, standing or lying, mostly holds a star | 85 |
| zodiac, in tub | a figure in the zodiac circle in a tub, naked or clothed (pages f70v1 to f72r1) | 41 |
| baths, figure | a naked woman in a bath, in a tub or in a row of figures | 30 |
| baths, water | pipe, outlet, stream of water, edge of a tub with a group of women | 20 |
| star | a star in the field of stars (f68r) | 15 |
| moon face | the round face of the moon in the diagram f67r2 (the transcription records it as "at a star") | 8 |
| diagram band | text in a band or on the perimeter of a circular diagram, at a sector, not at a single thing | 32 |
| plant piece | root, leaf or small plant in the pharmaceutical section | 60 |
| vessel | a vessel in the pharmaceutical section | 3 |
| rosette | a place on the fold-out folio with rosettes; the thing the label belongs to mostly cannot be determined | 34 |
| text without drawing | a word or line without a drawing: the column at the edge of f66r, the corner text of rosettes | 11 |
| not seen | an occurrence without a rectangle, I did not see it | 18 |

- Verdict: **same thing** (the same drawn), **same kind of thing** (all occurrences at one kind from the table; figures of the zodiac and of the baths I take as one kind), **similar** (related kinds, say a figure in a bath and a stream of water next to her), **completely different things** (at least two different kinds), **cannot be told** (I did not see the second occurrence, or no occurrence stands at a clear thing).
- The chance check is from the transcription, not from the eyes: `scripts/figures/label_crops.py --chance` shuffles the words among all 1,037 label places (2,000 times) and counts the words all of whose occurrences are of one kind by the type of locus.

## Table: word, occurrences, what is drawn, verdict

Sorted by the number of occurrences. The number after the locus is the number of the label in `docs/popisky/<stránka>.md`.

| word | locus (label number) | kind | what is drawn there | verdict for the word |
|---|---|---|---|---|
| `otedy` (10×) | f73r.3 (no. 3) | zodiac, naked | a naked figure with a star, outer circle at the top; label between two figures | **completely different things** |
|  | f73v.23 (no. 21) | zodiac, naked | a naked figure in the inner circle |  |
|  | f75v.54 (no. 31) | baths, water | left edge of a tub full of women, first in the column of labels |  |
|  | f77r.3 (no. 3) | baths, water | between two outlets of a pipe from which water drips |  |
|  | f82v.2 (no. 2) | baths, figure | a naked woman with a pipe that ends in a red tip |  |
|  | f84r.8 (no. 8) | baths, figure | a woman in a green bath under the arch of a canopy |  |
|  | fRos.72 (no. 62) | rosette | middle rosette, vertically between towers |  |
|  | fRos.107 (no. 95) | not seen | without a rectangle |  |
|  | fRos.111 (no. 99) | rosette | on the band between two rosettes |  |
|  | fRos.130 (no. 115) | rosette | sector of the lower rosette |  |
| `otaly` (9×) | f70v2.15 (no. 13) | zodiac, in tub | a figure in a tub, outer circle at the bottom | **completely different things** |
|  | f70v1.6 (no. 5) | zodiac, in tub | a figure in a tub, outer circle on the right |  |
|  | f72v3.31 (no. 29) | not seen | without a rectangle |  |
|  | f72v3.32 (no. 30) | zodiac, naked | a naked standing figure, label vertically next to her |  |
|  | f73r.1 (no. 1) | zodiac, naked | a naked figure with a star, outer circle at the top |  |
|  | f73r.6 (no. 5) | zodiac, naked | a naked figure, second circle |  |
|  | f84r.47 (no. 13) | baths, water | a blue stream of water on the left edge next to the text |  |
|  | f88r.6 (no. 6) | plant piece | a bundle of pale roots with a green leaf |  |
|  | f99v.6 (no. 6) | plant piece | a green saw-toothed leaf in the upper row |  |
| `oky` (8×) | f68r3.15 (no. 6) | star | between stars of the star field (`chky oky`) | **completely different things** |
|  | f70v2.6 (no. 4) | zodiac, in tub | between two figures in tubs, outer circle at the top |  |
|  | f72v3.22 (no. 20) | zodiac, naked | between two naked standing figures |  |
|  | f73r.26 (no. 24) | zodiac, naked | a lying figure in the inner circle at an animal |  |
|  | f73v.25 (no. 23) | zodiac, naked | a figure in the inner circle at an archer |  |
|  | fRos.147 (no. 121) | not seen | without a rectangle |  |
|  | f99r.4 (no. 4) | plant piece | a red-brown hanging root in the upper row |  |
|  | f99r.24 (no. 19) | plant piece | a yellow root with a fan of spikes |  |
| `okal` (7×) | f67r2.22 (no. 14) | diagram band | in a sector of the diagram above the red moon face | **completely different things** |
|  | f67v1.3 (no. 3) | diagram band | in the band of little rectangles on the perimeter of the circle (`okal ary`) |  |
|  | f72r2.9 (no. 8) | zodiac, naked | between two naked figures with a star |  |
|  | f72r2.11 (no. 10) | zodiac, naked | a naked figure with a star |  |
|  | f72v1.16 (no. 13) | zodiac, naked | a naked figure, inner circle |  |
|  | f73v.27 (no. 24) | zodiac, naked | a lying figure, inner circle |  |
|  | f82r.36 (no. 4) | baths, figure | a woman with a raised hand in a green bath under a shower of water |  |
| `okol` (7×) | f67v1.5 (no. 5) | diagram band | in the band of little rectangles on the perimeter of the circle, stars below it | **completely different things** |
|  | f73v.1 (no. 1) | zodiac, naked | a naked figure, outer circle at the top |  |
|  | f82v.44 (no. 10) | baths, figure | a woman standing in a tub, holding a green pipe above her head |  |
|  | f88r.15 (no. 10) | plant piece | between a brown root, a green leaf and a stump with roots |  |
|  | f89r2.10 (no. 7) | plant piece | a large yellow-green tangled root |  |
|  | f101v.10 (no. 10) | plant piece | a small plant with green leaves at an orange root |  |
|  | f102v2.7 (no. 7) | plant piece | a green lobed leaf |  |
| `otal` (7×) | f70v2.16 (no. 14) | zodiac, in tub | between two figures in tubs at the bottom (`otal arar`) | **completely different things** |
|  | f70v1.11 (no. 10) | zodiac, in tub | a figure in a tub, outer circle on the left |  |
|  | f70v1.16 (no. 14) | zodiac, in tub | a figure in a tub in the inner circle at a goat |  |
|  | f72r2.23 (no. 21) | zodiac, naked | a naked figure in the inner circle above the pair in the middle |  |
|  | f73r.28 (no. 26) | zodiac, naked | a lying figure under the animal in the middle |  |
|  | f75v.50 (no. 27) | baths, water | left edge of a tub full of women (`otal opal`) |  |
|  | f99v.27 (no. 19) | plant piece | a pinkish root with a stump next to a red vessel |  |
| `ary` (6×) | f67v1.3 (no. 3) | diagram band | in the band of little rectangles on the perimeter of the circle (`okal ary`) | **completely different things**; always the last word of a multi-word label |
|  | f72r1.4 (no. 3) | zodiac, naked | a naked figure with a star, outer circle |  |
|  | f72r1.16 (no. 14) | zodiac, in tub | a figure in a tub in the inner circle at a bull (`okeey ary`) |  |
|  | f72r2.12 (no. 11) | zodiac, naked | a naked figure with a star (`okeey ary`) |  |
|  | fRos.73 (no. 63) | rosette | middle rosette, vertically between towers |  |
|  | f99v.5 (no. 5) | plant piece | a dark red root with fingers (`dar ary`) |  |
| `okeey` (6×) | f69r.8 (no. 4) | diagram band | above the perimeter of the wheel with sectors | **completely different things** |
|  | f72r1.16 (no. 14) | zodiac, in tub | a figure in a tub in the inner circle at a bull |  |
|  | f72r2.12 (no. 11) | zodiac, naked | a naked figure with a star |  |
|  | f72v1.25 (no. 21) | zodiac, naked | between two naked figures above the scales |  |
|  | f73r.10 (no. 9) | zodiac, naked | a lying naked figure, outer circle |  |
|  | f75v.51 (no. 28) | baths, water | above a tub full of women (`okeey lol`) |  |
| `otar` (6×) | f67r2.57 (no. 25) | moon face | vertically next to the yellow moon face | **completely different things**; always the first word of a two-word or three-word label |
|  | f70v2.22 (no. 19) | zodiac, in tub | a figure in a tub, inner circle |  |
|  | f70v2.23 (no. 20) | zodiac, in tub | the neighbouring figure in a tub, inner circle |  |
|  | f71v.9 (no. 8) | zodiac, in tub | a figure in a tub |  |
|  | f71v.16 (no. 14) | zodiac, in tub | a figure in a tub, inner circle |  |
|  | f88v.4 (no. 4) | plant piece | an orange twisted root with a tuft |  |
| `otchdy` (6×) | f67v2.1 (no. 1) | diagram band | upper left corner of the page at a trio of round faces | **completely different things** |
|  | f68r1.23 (no. 16) | star | a star in the star field |  |
|  | f77r.49 (no. 9) | baths, figure | a woman in a shell-like tub at the left edge |  |
|  | fRos.45 (no. 38) | not seen | without a rectangle |  |
|  | fRos.50 (no. 42) | rosette | at the edge of a rosette with petals, on the fold |  |
|  | fRos.108 (no. 96) | rosette | on the band between rosettes, next to `otody` |  |
| `air` (5×) | f66r.26 (no. 25) | text without drawing | a word in the column at the left edge of the text, without a drawing | **completely different things**; on f69r twice on the perimeter of the same wheel |
|  | f67r2.64 (no. 32) | moon face | vertically between the moon faces and the large star in the middle |  |
|  | f69r.10 (no. 6) | diagram band | on the perimeter of the wheel with sectors |  |
|  | f69r.15 (no. 11) | diagram band | on the perimeter of the wheel with sectors |  |
|  | f72v2.5 (no. 4) | zodiac, naked | a naked figure with a star, outer circle |  |
| `daiin` (5×) | f66r.82 (no. 47) | text without drawing | a line of text at a lying figure at the bottom of the page | **completely different things** |
|  | f67r2.56 (no. 24) | moon face | next to the red moon face |  |
|  | f69r.19 (no. 15) | diagram band | on the perimeter of the wheel with sectors |  |
|  | f72r3.9 (no. 7) | zodiac, naked | a pale naked figure, outer circle at the bottom |  |
|  | f72v3.13 (no. 12) | zodiac, naked | a pale naked figure, outer circle at the bottom |  |
| `dar` (5×) | f67v1.4 (no. 4) | diagram band | in the band of little rectangles on the perimeter of the circle | **completely different things**; two roots in the pharmaceutical section are the same thing (recto and verso of folio 99) |
|  | f69r.7 (no. 3) | diagram band | above the perimeter of the wheel with sectors |  |
|  | f78r.44 (no. 3) | baths, water | next to the chain of tubs through which water flows |  |
|  | f99r.35 (no. 26) | plant piece | a dark red root with trickling fingers |  |
|  | f99v.5 (no. 5) | plant piece | a dark red root with trickling fingers |  |
| `okaiin` (5×) | f72r3.12 (no. 10) | zodiac, naked | a pale naked figure | **completely different things** |
|  | f72v2.21 (no. 19) | zodiac, naked | a naked figure with a star |  |
|  | f83v.35 (no. 4) | baths, water | the mouth of a green pipe from which water flows |  |
|  | f88v.14 (no. 9) | plant piece | a pale branched root between green leaves |  |
|  | f89r1.14 (no. 9) | plant piece | a long pale root coiled into a loop |  |
| `okaly` (5×) | f72r2.10 (no. 9) | zodiac, naked | a naked figure with a star, outer circle | **same kind of thing**; five times at a naked female figure |
|  | f72r2.18 (no. 17) | zodiac, naked | a figure in the inner circle |  |
|  | f72v3.9 (no. 8) | zodiac, naked | a pale naked figure |  |
|  | f72v3.17 (no. 16) | zodiac, naked | a pale naked figure |  |
|  | f80r.3 (no. 3) | baths, figure | a naked woman in the upper row of figures |  |
| `okar` (5×) | f67r2.3 (no. 3) | diagram band | red text in the outer band of the circle at the top | **completely different things**; on f67r2 twice as the last word of the red text in the outer band |
|  | f67r2.10 (no. 10) | diagram band | red text in the outer band of the circle at the bottom |  |
|  | f80r.9 (no. 9) | baths, figure | a naked woman in the upper row, held by a smaller figure |  |
|  | fRos.131 (no. 116) | not seen | without a rectangle |  |
|  | f99r.2 (no. 2) | plant piece | first piece in the upper row next to a red vessel |  |
| `okary` (5×) | f72v3.27 (no. 25) | zodiac, naked | a pale naked figure | **completely different things** |
|  | f73r.23 (no. 21) | zodiac, naked | a naked figure with a star |  |
|  | f80r.5 (no. 5) | baths, figure | a naked woman in the upper row of figures |  |
|  | fRos.25 (no. 22) | rosette | upper rosette, vertically at the rays from the outlet above the star field |  |
|  | f99r.11 (no. 11) | plant piece | a brown root with tendrils in the upper row on the right |  |
| `okeody` (5×) | f72v2.15 (no. 14) | zodiac, naked | a pale figure | **completely different things**; on f102v1 at two neighbouring, differently looking roots |
|  | f73r.7 (no. 6) | zodiac, naked | a naked figure with a star |  |
|  | f73v.6 (no. 5) | zodiac, naked | a naked figure with a star |  |
|  | f102v1.2 (no. 2) | plant piece | a white fan-shaped stump with orange rootlets next to a vessel |  |
|  | f102v1.3 (no. 3) | plant piece | the neighbouring pink tuber with orange rootlets |  |
| `otol` (5×) | f68r1.25 (no. 18) | star | a star in the star field | **completely different things**; in the baths twice at a pipe |
|  | f77r.5 (no. 5) | baths, water | between outlets of a pipe (two labels further than `otedy`) |  |
|  | f77v.2 (no. 2) | baths, water | a branched pipe between two women |  |
|  | fRos.149 (no. 123) | not seen | without a rectangle |  |
|  | f101v.3 (no. 3) | plant piece | a small plant with green leaves in the upper row |  |
| `char` (4×) | f69r.9 (no. 5) | diagram band | on the perimeter of the wheel with sectors | **completely different things**; always inside a multi-word label |
|  | f71v.2 (no. 1) | zodiac, in tub | a clothed figure in a tub with a star |  |
|  | f72r1.7 (no. 6) | zodiac, naked | a naked figure with a star |  |
|  | f100r.5 (no. 5) | plant piece | a small plant with green leaves at the top right |  |
| `dal` (4×) | f67r2.58 (no. 26) | moon face | vertically next to the yellow moon face | **completely different things**; on f75v twice in the compartment above a woman |
|  | f69r.19 (no. 15) | diagram band | on the perimeter of the wheel with sectors |  |
|  | f75v.23 (no. 12) | baths, figure | the compartment above a woman in a row of women in a bath, second line |  |
|  | f75v.31 (no. 20) | baths, figure | the compartment above another woman of the same row, second line (the first is `dary`) |  |
| `okain` (4×) | f67r2.28 (no. 15) | moon face | at the red moon face | **completely different things** |
|  | f77v.1 (no. 1) | baths, water | above the pipe held by a woman in a tub |  |
|  | f82v.41 (no. 7) | baths, figure | two women in a green bath |  |
|  | f89r2.29 (no. 15) | vessel | an ornamented green-red vessel (between it and a green leaf) |  |
| `okchdy` (4×) | f78r.2 (no. 2) | baths, water | above the chain of tubs with water at the top of the page | **completely different things** |
|  | f83v.34 (no. 3) | baths, figure | a woman pouring water from a vessel |  |
|  | fRos.90 (no. 79) | rosette | right rosette, blue dotted field at the flower |  |
|  | fRos.125 (no. 110) | rosette | sector of the lower rosette, vertically |  |
| `okedy` (4×) | f72v1.28 (no. 24) | zodiac, naked | a pale figure at a hole in the parchment | **completely different things** |
|  | f84r.4 (no. 4) | baths, figure | women in a green bath under the arch of a canopy |  |
|  | fRos.24 (no. 21) | rosette | upper rosette, vertically at the rays from the outlet (neighbour `okary`) |  |
|  | fRos.104 (no. 92) | rosette | vertically between two rosettes |  |
| `okody` (4×) | f70v2.12 (no. 10) | zodiac, in tub | between two clothed figures in tubs | **completely different things** |
|  | fRos.34 (no. 31) | not seen | without a rectangle |  |
|  | fRos.55 (no. 46) | rosette | vertically between rosettes |  |
|  | f102v2.10 (no. 9) | plant piece | a brown plant piece next to a vessel |  |
| `oteedy` (4×) | f73v.3 (no. 3) | zodiac, naked | a naked figure, outer circle at the top | **completely different things** |
|  | f82v.48 (no. 14) | baths, water | inside a blue-green arch above a green bath |  |
|  | fRos.63 (no. 53) | rosette | at the wavy edge of the middle rosette |  |
|  | fRos.127 (no. 112) | rosette | sector of the lower rosette, vertically |  |
| `oteey` (4×) | f72r3.9 (no. 7) | zodiac, naked | a pale figure, outer circle at the bottom | **completely different things**; in the zodiac both times the first word of a two-word label right at the bottom of the circle |
|  | f72v3.14 (no. 13) | zodiac, naked | a pale figure, outer circle at the bottom |  |
|  | f75v.55 (no. 32) | baths, water | left edge of a tub full of women, right under `otedy` |  |
|  | fRos.61 (no. 52) | rosette | an empty area at a wavy structure |  |
| `otoldy` (4×) | fRos.45 (no. 38) | not seen | without a rectangle | **same kind of thing**; three roots; I did not see the fourth occurrence on the rosettes |
|  | f89r1.4 (no. 4) | plant piece | a yellow-green bent root with a thick stem |  |
|  | f99r.14 (no. 14) | plant piece | a light green bent root with fingers |  |
|  | f99v.2 (no. 2) | plant piece | a reddish spiny hanging root next to a vessel |  |
| `otoly` (4×) | f72v3.10 (no. 9) | zodiac, naked | a pale figure | **completely different things**; in the baths twice above a woman in the row |
|  | f75v.37 (no. 26) | baths, figure | the compartment above a woman at the right end of the row |  |
|  | f84r.11 (no. 11) | baths, figure | a woman in a green bath under the arch of a canopy |  |
|  | f101v.8 (no. 8) | plant piece | a small plant with green leaves at the top left |  |
| `arar` (3×) | f70v2.16 (no. 14) | zodiac, in tub | between two figures in tubs at the bottom | **completely different things**; always the second word of a two-word label |
|  | f71r.2 (no. 1) | zodiac, in tub | a clothed figure in a tub with a star |  |
|  | fRos.71 (no. 61) | rosette | middle rosette, vertically between towers |  |
| `chdy` (3×) | f69r.14 (no. 10) | diagram band | on the perimeter of the wheel with sectors, the last word of four | **completely different things** |
|  | f73r.17 (no. 16) | zodiac, naked | a pale lying figure |  |
|  | fRos.151 (no. 125) | not seen | without a rectangle |  |
| `dary` (3×) | f66r.4 (no. 4) | text without drawing | a word in the column at the left edge of the text, without a drawing | **completely different things** |
|  | f75v.30 (no. 19) | baths, figure | the compartment above a woman in the row, first line (the second is `dal`) |  |
|  | f88r.14 (no. 9) | plant piece | between a green leafy piece and a brown root |  |
| `okaldy` (3×) | f72r2.27 (no. 25) | zodiac, naked | a naked figure, inner circle | **same kind of thing**; three times at a naked female figure |
|  | f72v3.18 (no. 17) | zodiac, naked | a pale naked figure |  |
|  | f82r.37 (no. 5) | baths, figure | a woman in a green bath, neighbour of the one with `okal` |  |
| `okam` (3×) | f72r2.25 (no. 23) | zodiac, naked | a naked figure, inner circle | **completely different things** |
|  | f72v3.4 (no. 3) | zodiac, naked | between two naked figures with a star |  |
|  | f89v2.2 (no. 2) | plant piece | a bundle of thin orange roots next to a vessel |  |
| `okeoly` (3×) | f70v2.18 (no. 16) | zodiac, in tub | a figure in a tub | **completely different things** |
|  | f72v1.5 (no. 4) | zodiac, naked | a naked figure with a star |  |
|  | f99r.25 (no. 20) | plant piece | an orange-brown tapered stump |  |
| `okeos` (3×) | f73r.20 (no. 19) | zodiac, naked | a naked figure, label vertical | **completely different things** |
|  | f73v.19 (no. 18) | zodiac, naked | a naked figure, label vertical |  |
|  | f102v2.6 (no. 6) | plant piece | between green leaves above a blue little square |  |
| `okor` (3×) | f82r.34 (no. 2) | baths, figure | a woman in a tub pointing with her hand to a shower of water | **completely different things** |
|  | fRos.43 (no. 36) | not seen | without a rectangle |  |
|  | f99r.8 (no. 8) | plant piece | a stump made of little tubes in the upper row |  |
| `olaiin` (3×) | f72r3.24 (no. 21) | zodiac, naked | a pale naked figure | **completely different things** |
|  | f82r.44 (no. 12) | baths, figure | under the heads of women peeking out of a green bath |  |
|  | f89v1.23 (no. 7) | plant piece | between two pale roots with green leaves |  |
| `ols` (3×) | f67r2.2 (no. 2) | diagram band | text in the outer band of the circle | **similar**; three times text in the band of a circular diagram, never at a single thing |
|  | f67v1.12 (no. 12) | diagram band | in the band of little rectangles on the perimeter of the circle |  |
|  | fRos.75 (no. 65) | rosette | between scale bands at the centre of the rosettes |  |
| `otalam` (3×) | f69r.19 (no. 15) | diagram band | on the perimeter of the wheel with sectors | **completely different things** |
|  | f70v2.25 (no. 22) | zodiac, in tub | a figure in a green tub, inner circle |  |
|  | f99r.13 (no. 13) | plant piece | a long horizontal orange-brown root |  |
| `otaldy` (3×) | f70v2.17 (no. 15) | zodiac, in tub | between two figures in tubs at the bottom | **completely different things** |
|  | f88r.12 (no. 7) | vessel | between a red vessel and an orange root |  |
|  | f101v.2 (no. 2) | plant piece | a small plant with green leaves in the upper row |  |
| `otody` (3×) | f70v2.9 (no. 7) | zodiac, in tub | a woman in a tub with a star | **completely different things** |
|  | fRos.84 (no. 74) | rosette | in the row of vertical labels in the band under the middle rosette |  |
|  | fRos.109 (no. 97) | rosette | on the band between rosettes, next to `otchdy` |  |
| `otor` (3×) | f68r1.26 (no. 19) | star | a star at the left edge of the field | **completely different things** |
|  | f88r.24 (no. 14) | plant piece | a stump with orange roots and a green leaf (`otor am`) |  |
|  | f99v.3 (no. 3) | plant piece | a root fringed in red in the upper row (`otor chy`) |  |
| `oty` (3×) | f70v2.5 (no. 3) | zodiac, in tub | a naked woman in a tub, outer circle at the top | **same kind of thing**; three times at a woman in water or in a tub; on f70v2 at two figures with one between |
|  | f70v2.7 (no. 5) | zodiac, in tub | a naked woman in a tub, one over (`oty ar`) |  |
|  | f75v.28 (no. 17) | baths, figure | the compartment above a woman in the row of women in a bath, first line |  |
| `qokal` (3×) | f66r.13 (no. 13) | text without drawing | a word in the column at the left edge of the text, without a drawing | **cannot be told**; I saw one occurrence of three |
|  | f75v.25 (no. 14) | baths, figure | the compartment above a woman in the row of women in a bath, second line |  |
|  | fRos.157 (no. 131) | not seen | without a rectangle |  |
| `ain` (2×) | fRos.3 (no. 1) | text without drawing | a column of short lines in the upper left corner of the rosettes, not a label of a thing | **completely different things** |
|  | f99r.7 (no. 7) | plant piece | a yellow-green tangled piece in the upper row |  |
| `araly` (2×) | f69r.17 (no. 13) | diagram band | under the perimeter of the wheel with sectors | **completely different things**; both times the last word |
|  | f70v1.15 (no. 13) | zodiac, in tub | a figure in a tub in the inner circle at a goat |  |
| `arom` (2×) | f71v.2 (no. 1) | zodiac, in tub | a clothed figure in a tub with a star (`char arom`) | **completely different things** |
|  | f101v.11 (no. 11) | plant piece | between an orange root and green leaves |  |
| `cheoldy` (2×) | f72v2.9 (no. 8) | zodiac, naked | a pale figure at the right edge | **same kind of thing**; the same page |
|  | f72v2.19 (no. 18) | zodiac, naked | a pale figure with a star |  |
| `ches` (2×) | f72r3.7 (no. 5) | zodiac, naked | a pale figure at the edge, label vertical | **completely different things**; both times the last word |
|  | f89r1.12 (no. 7) | plant piece | a thick pale root with a loop next to a red vessel |  |
| `chky` (2×) | f67r2.11 (no. 11) | diagram band | red text in the outer band of the circle | **completely different things** |
|  | f68r3.15 (no. 6) | star | between stars of the star field |  |
| `chol` (2×) | f68r2.25 (no. 18) | star | a star in the star field (`odair chol`) | **completely different things** |
|  | f89r1.12 (no. 7) | plant piece | a thick pale root with a loop (`chol ches`) |  |
| `chor` (2×) | f99v.28 (no. 20) | plant piece | a brown-yellow fan-shaped root | **same kind of thing**; two plant pieces, not similar in shape and colour |
|  | f102v2.4 (no. 4) | plant piece | a dark green leaf above a brown root |  |
| `dair` (2×) | f69r.14 (no. 10) | diagram band | on the perimeter of the wheel with sectors on the right | **same kind of thing**; the same page, twice the perimeter of the same wheel |
|  | f69r.18 (no. 14) | diagram band | on the perimeter of the wheel with sectors at the bottom left |  |
| `daldy` (2×) | f75v.22 (no. 11) | baths, figure | the compartment above a woman in the row, first line | **same kind of thing**; the same page, two different women of the same row |
|  | f75v.32 (no. 21) | baths, figure | the compartment above another woman of the same row, first line |  |
| `dam` (2×) | f65r.1 (no. 1) | not seen | without a rectangle (herbal page) | **cannot be told**; one occurrence not seen |
|  | f99r.40 (no. 31) | plant piece | a root with a green leaf at the right edge |  |
| `dan` (2×) | f71v.10 (no. 9) | zodiac, in tub | a clothed figure in a tub | **completely different things**; both times the last word |
|  | f89r1.14 (no. 9) | plant piece | a long pale root coiled into a loop |  |
| `darol` (2×) | f75v.21 (no. 10) | baths, figure | the compartment above a woman in the row, second line | **similar**; both times at a naked woman in a green bath; on f82r rather at a stream of water |
|  | f82r.35 (no. 3) | baths, water | above a shower of water next to a pointing woman |  |
| `dchdy` (2×) | f77r.6 (no. 6) | baths, water | between outlets of a pipe (neighbour of `otol` and `otedy`) | **completely different things** |
|  | f100v.8 (no. 8) | plant piece | a small tree with a green crown |  |
| `dchol` (2×) | f68r2.12 (no. 5) | star | a star in the star field | **same kind of thing**; twice one star, two different diagrams of the same fold-out folio |
|  | f68r3.10 (no. 1) | star | a star next to a cluster of seven little stars |  |
| `doly` (2×) | f66r.11 (no. 11) | text without drawing | a word in the column at the left edge of the text, without a drawing | **completely different things**; on f66r it does not stand at a drawing |
|  | f89r2.2 (no. 2) | plant piece | an orange root next to a vessel |  |
| `ocfhhy` (2×) | f72v3.12 (no. 11) | zodiac, naked | a pale figure at the bottom | **same kind of thing** |
|  | f72v1.7 (no. 6) | zodiac, naked | between naked figures, one with a crown |  |
| `odair` (2×) | f68r2.25 (no. 18) | star | a star in the star field | **completely different things** |
|  | f69r.6 (no. 2) | diagram band | on the perimeter of the wheel with sectors |  |
| `odal` (2×) | f72v1.10 (no. 9) | zodiac, naked | a naked figure | **completely different things** |
|  | fRos.65 (no. 55) | rosette | at the wavy edge of the middle rosette |  |
| `oeedy` (2×) | f72v3.25 (no. 23) | zodiac, naked | a pale lying figure | **same kind of thing** |
|  | f72v2.23 (no. 21) | zodiac, naked | between two naked figures |  |
| `oeeodaiin` (2×) | f72r3.10 (no. 8) | zodiac, naked | a pale figure at the bottom | **same kind of thing** |
|  | f72v2.3 (no. 2) | zodiac, naked | a naked figure with a star at the top |  |
| `okalar` (2×) | f72r2.8 (no. 7) | zodiac, naked | between two naked figures with a star | **same kind of thing** |
|  | f72r3.22 (no. 19) | zodiac, naked | a pale figure |  |
| `okaram` (2×) | f70v2.27 (no. 24) | zodiac, in tub | a figure in a tub | **same kind of thing**; once in a tub, once naked standing |
|  | f72r2.3 (no. 3) | zodiac, naked | between two naked standing figures at the top |  |
| `okchy` (2×) | f67r2.5 (no. 5) | diagram band | red text in the outer band of the circle | **cannot be told**; neither occurrence stands at a clear thing |
|  | fRos.51 (no. 43) | rosette | at the edge of a rosette on the fold, next to `otchdy` |  |
| `okealar` (2×) | f70v1.16 (no. 14) | zodiac, in tub | a figure in a tub in the inner circle at a goat | **same kind of thing**; once in a tub, once naked standing |
|  | f72r2.5 (no. 5) | zodiac, naked | a naked standing figure with a star at the top |  |
| `okeeos` (2×) | f73r.32 (no. 30) | zodiac, naked | a naked figure | **completely different things** |
|  | f100r.16 (no. 12) | plant piece | a small plant with a forked green leaf and a root |  |
| `okodar` (2×) | f67r2.63 (no. 31) | moon face | vertically next to the yellow moon face | **similar**; the same page; once right at the face, once in a sector between the faces and the star |
|  | f67r2.67 (no. 35) | moon face | in a sector between the large star and the moon faces |  |
| `okolar` (2×) | f71v.4 (no. 3) | zodiac, in tub | a clothed figure in a tub with a star | **completely different things** |
|  | fRos.124 (no. 109) | rosette | sector of the lower rosette |  |
| `okoldy` (2×) | f68r1.28 (no. 21) | star | a star in the star field | **completely different things** |
|  | f82v.45 (no. 11) | baths, water | a thing like a shower or a jellyfish with green streams at the right edge |  |
| `okolo` (2×) | f80r.4 (no. 4) | baths, figure | a naked woman in the upper row of figures | **completely different things** |
|  | f99r.12 (no. 12) | plant piece | an orange hairy root next to a red vessel |  |
| `okolshy` (2×) | f70v1.9 (no. 8) | zodiac, in tub | a figure in a tub | **same kind of thing**; both times a woman in water: in the tub of the zodiac and in the bath under the arch |
|  | f84r.10 (no. 10) | baths, figure | a woman in a green bath under the arch of a canopy |  |
| `okos` (2×) | f68r3.13 (no. 4) | star | a star at the inner circle | **completely different things** |
|  | f99r.33 (no. 24) | plant piece | a pale dotted twisted root next to a vessel |  |
| `okydy` (2×) | f70v2.19 (no. 17) | zodiac, in tub | between two figures in tubs | **same kind of thing**; once in a tub, once naked |
|  | f72v1.24 (no. 20) | zodiac, naked | a naked bent-over figure |  |
| `olkeedal` (2×) | f57v.8 (no. 4) | diagram band | in the centre of the disc between a figure and a cloud in the shape of a flower | **completely different things** |
|  | f77v.3 (no. 3) | baths, water | above the pipe at the top of the page |  |
| `olky` (2×) | f80r.7 (no. 7) | baths, figure | a woman with a crown sitting on a blue tub | **completely different things** |
|  | f99v.30 (no. 22) | plant piece | a red-brown fan-shaped root |  |
| `opaiin` (2×) | f73r.19 (no. 18) | zodiac, naked | a pale figure | **completely different things** |
|  | fRos.49 (no. 41) | rosette | at the edge of a rosette with petals |  |
| `opal` (2×) | f72v3.30 (no. 28) | not seen | without a rectangle | **cannot be told**; one occurrence not seen |
|  | f75v.50 (no. 27) | baths, water | left edge of a tub full of women (`otal opal`) |  |
| `opar` (2×) | fRos.27 (no. 24) | rosette | upper rosette, at the rays from the outlet (neighbours `okedy`, `okary`) | **cannot be told**; the same page, two different places of the rosettes |
|  | fRos.68 (no. 58) | rosette | at the wavy edge of the middle rosette |  |
| `opchdy` (2×) | fRos.96 (no. 84) | rosette | at a projection of the lower left rosette | **cannot be told**; one occurrence not seen |
|  | fRos.156 (no. 130) | not seen | without a rectangle |  |
| `opy` (2×) | fRos.64 (no. 54) | rosette | at the wavy edge of the middle rosette (neighbours `oteedy`, `odal`) | **cannot be told**; the same page, two different places of the rosettes |
|  | fRos.81 (no. 71) | rosette | in the row of vertical labels in the band under the middle rosette |  |
| `orary` (2×) | f72r2.19 (no. 18) | zodiac, naked | a figure in the inner circle | **completely different things** |
|  | fRos.9 (no. 7) | text without drawing | a column of short lines in the upper left corner of the rosettes, not a label of a thing |  |
| `oror` (2×) | f102v2.3 (no. 3) | plant piece | a dark leaf next to a blue vessel | **cannot be told**; one occurrence not seen |
|  | f116v.1 (no. 1) | not seen | without a rectangle (last page, a line of text) |  |
| `ory` (2×) | f72r3.18 (no. 15) | zodiac, naked | a pale naked figure | **same kind of thing**; both times a naked female figure |
|  | f75v.27 (no. 16) | baths, figure | the compartment above a woman in the row, second line |  |
| `osal` (2×) | fRos.41 (no. 34) | not seen | without a rectangle | **cannot be told**; one occurrence not seen |
|  | f88r.2 (no. 2) | plant piece | a brown-red root with a pale stem |  |
| `otaiin` (2×) | f71v.7 (no. 6) | zodiac, in tub | a clothed figure in a tub with a star | **same kind of thing**; both in a tub |
|  | f72r1.9 (no. 8) | zodiac, in tub | a figure in a tub, inner circle at the bottom (`otaiin otain`) |  |
| `otain` (2×) | f72r1.9 (no. 8) | zodiac, in tub | a figure in a tub, inner circle at the bottom (`otaiin otain`) | **similar**; a figure in a tub and a group of women in a bath |
|  | f81v.28 (no. 1) | baths, water | left edge of the green bath with women (`otain olkal`) |  |
| `otair` (2×) | f72r2.14 (no. 13) | zodiac, naked | a naked figure | **completely different things**; both times the first word of two |
|  | f89v2.12 (no. 8) | plant piece | an orange twisted root with a green leaf |  |
| `otalaiin` (2×) | f70v1.14 (no. 12) | zodiac, in tub | a figure in a tub at a goat | **same kind of thing**; both in a tub |
|  | f71v.15 (no. 13) | zodiac, in tub | a figure clothed in red in a tub |  |
| `otaldar` (2×) | f70v2.11 (no. 9) | zodiac, in tub | a clothed figure with a cap in a tub | **same kind of thing**; both clothed, in a tub |
|  | f71r.17 (no. 15) | zodiac, in tub | a clothed figure in a tub |  |
| `otaraldy` (2×) | f72r1.8 (no. 7) | zodiac, naked | a naked figure with a star | **same kind of thing**; both naked |
|  | f72r2.7 (no. 6) | zodiac, naked | a naked figure with a star |  |
| `otcheody` (2×) | f68r1.10 (no. 3) | star | a star in the star field | **completely different things**; a star by itself and a figure holding a star; in both cases it may be a star |
|  | f72v3.6 (no. 5) | zodiac, naked | a naked figure holding a star |  |
| `otear` (2×) | f70v1.17 (no. 15) | zodiac, in tub | a figure in a tub in the inner circle at a goat | **completely different things** |
|  | f100r.3 (no. 3) | plant piece | a plant with large saw-toothed green leaves at the top |  |
| `otedal` (2×) | f82v.4 (no. 4) | baths, figure | a woman standing in a tub on one leg, under the end of a rainbow arch | **completely different things** |
|  | fRos.48 (no. 40) | rosette | at the edge of a rosette with petals |  |
| `oteody` (2×) | f73v.2 (no. 2) | zodiac, naked | a naked standing figure, outer circle at the top | **same kind of thing**; the same page, two different figures |
|  | f73v.13 (no. 12) | zodiac, naked | a lying figure on the right |  |
| `oteoly` (2×) | f72v1.4 (no. 3) | zodiac, naked | a naked figure with a star | **completely different things** |
|  | fRos.115 (no. 101) | rosette | next to a small ring with the sign T in the lower left corner |  |
| `oteos` (2×) | f69r.5 (no. 1) | diagram band | on the perimeter of the wheel with sectors | **completely different things**; both times the first word |
|  | f71r.2 (no. 1) | zodiac, in tub | a clothed figure in a tub with a star |  |
| `otochedy` (2×) | f68r1.35 (no. 27) | star | a star in the star field | **completely different things** |
|  | fRos.7 (no. 5) | text without drawing | a column of short lines in the upper left corner of the rosettes, not a label of a thing |  |
| `otoky` (2×) | f88r.5 (no. 5) | plant piece | between a brown-orange tuber and a bundle of pale roots | **same kind of thing**; two roots, not similar in shape and colour |
|  | f99v.9 (no. 9) | plant piece | a pink striped conical root |  |
| `otolor` (2×) | f67r2.62 (no. 30) | moon face | at the red moon face | **completely different things** |
|  | f77v.4 (no. 4) | baths, water | inside a system of pipes and tanks |  |
| `otory` (2×) | f89v2.11 (no. 7) | vessel | between a blue ornamented vessel and an orange root | **completely different things**; on f89v2 it is not certain whether it belongs to the vessel or to the root next to it |
|  | f102v2.8 (no. 8) | plant piece | a green lobed leaf |  |
| `rary` (2×) | f66r.1 (no. 1) | text without drawing | a word in the column at the left edge of the text, without a drawing | **completely different things**; on f66r it does not stand at a drawing |
|  | f71r.10 (no. 9) | zodiac, in tub | a clothed figure in a tub (`oteotey rary`) |  |
| `sary` (2×) | f67v2.20 (no. 4) | diagram band | under the central sign of the diagram (a square with green corners) | **completely different things** |
|  | f99v.17 (no. 13) | plant piece | a dark brown fan-shaped root |  |
| `shar` (2×) | f71v.16 (no. 14) | zodiac, in tub | a figure in a tub, inner circle (`otar shar`) | **same kind of thing**; both times the second word |
|  | f72r3.30 (no. 26) | zodiac, naked | a pale figure (`ytoar shar`) |  |
| `sheey` (2×) | f68r2.29 (no. 22) | star | a star in the star field | **cannot be told**; one occurrence not seen |
|  | f116v.1 (no. 1) | not seen | without a rectangle (last page, a line of text) |  |
| `sheol` (2×) | f73v.7 (no. 6) | zodiac, naked | a naked figure with a star | **completely different things** |
|  | f89v2.5 (no. 5) | plant piece | a small pale root |  |
| `ykaly` (2×) | f66r.10 (no. 10) | text without drawing | a word in the column at the left edge of the text, without a drawing | **cannot be told**; neither occurrence stands at a thing |
|  | f67r2.9 (no. 9) | diagram band | red text in the outer band of the circle |  |
| `ykchdy` (2×) | f68r1.29 (no. 22) | star | a star in the star field | **completely different things** |
|  | f100v.7 (no. 7) | plant piece | a small plant with green leaves and an orange root (neighbour `dchdy`) |  |
| `ykedy` (2×) | f75v.35 (no. 24) | baths, figure | the compartment above a woman in the row, second line | **completely different things** |
|  | fRos.126 (no. 111) | rosette | sector of the lower rosette, vertically |  |
| `ykeedy` (2×) | f72v1.21 (no. 18) | zodiac, naked | a pale naked figure | **same kind of thing** |
|  | f73r.9 (no. 8) | zodiac, naked | a naked figure with a star |  |
| `ykees` (2×) | f66r.82 (no. 47) | text without drawing | a line of text at a lying figure at the bottom of the page | **cannot be told**; neither occurrence stands at a clear thing |
|  | f67r2.12 (no. 12) | diagram band | red text vertically inside the circle |  |
| `ykeody` (2×) | f67r2.5 (no. 5) | diagram band | red text in the outer band of the circle | **completely different things** |
|  | f73v.12 (no. 11) | zodiac, naked | a lying naked figure |  |
| `ykey` (2×) | f73v.28 (no. 25) | zodiac, naked | a lying figure in the inner circle at an archer | **same kind of thing**; the same page, two lying figures of the same inner circle |
|  | f73v.31 (no. 28) | zodiac, naked | a lying figure in the inner circle at an archer |  |
| `ypaiin` (2×) | f72r3.8 (no. 6) | zodiac, naked | a pale figure at the bottom | **same kind of thing** |
|  | f73v.14 (no. 13) | zodiac, naked | a pale figure on the right |  |
| `ypal` (2×) | f73v.32 (no. 29) | zodiac, naked | a figure in the inner circle | **completely different things** |
|  | fRos.76 (no. 66) | rosette | between scale bands at the centre of the rosettes (neighbour `ols`) |  |
| `ytal` (2×) | f69r.10 (no. 6) | diagram band | on the perimeter of the wheel with sectors | **cannot be told**; one occurrence not seen |
|  | f101v.4 (no. 4) | not seen | without a rectangle (a plant piece according to the transcription) |  |
| `ytedar` (2×) | fRos.13 (no. 11) | rosette | at a wavy striped tongue at the top left | **cannot be told**; the same page, two different places of the rosettes |
|  | fRos.73 (no. 63) | rosette | middle rosette, vertically between towers (`ytedar ary`) |  |

Summary of verdicts:

| verdict | all 121 words | 45 words with three or more occurrences | 76 words with two |
|---|---|---|---|
| same thing | 0 | 0 | 0 |
| same kind of thing | 28 | 4 | 24 |
| similar | 4 | 1 | 3 |
| completely different things | 75 | 39 | 36 |
| cannot be told | 14 | 1 | 13 |

## What things with the same label have in common

### What the transcription does not see

- **Shape, colour and size it is not.** For roots with the same word (`otoldy`, `otoky`, `chor`, `okaiin`, `otor`, `oky`, `okeody`) I found no common feature; that agrees with the blind comparison of 2 Oct. The exception is `dar` on f99r and f99v.
- **Tub or naked figure: it follows the page, not the word.** In the zodiac the figures on pages f70v1 to f72r1 are in tubs, further on naked. Words that are on both groups of pages stand once at a figure in a tub and once at a naked one (`okaram`, `okealar`, `okydy`, `okeoly`, `otal`, `otaly`, `okeey`). The pairs "both in a tub" (`otaiin`, `otalaiin`, `otaldar`, `otar`) are all from pages where everyone is in a tub.
- **Repeated words stand together in rows of the same things.** Where a row of similar things is drawn and each has a label, there are many repeated words in that row and they are side by side:
  - f75v, the row of women with compartments above the head (labels 10 to 26): 11 of 17 labels carry a repeated word (`darol`, `daldy`, `dal`, `qokal`, `ory`, `oty`, `dary`, `dal`, `daldy`, `ykedy`, `otoly`).
  - f80r, the upper row of figures: labels 3, 4, 5, 7 and 9 (`okaly`, `okolo`, `okary`, `olky`, `okar`).
  - f82r, women in the green bath: four consecutive labels 2 to 5 (`okor`, `darol`, `okal`, `okaldy`).
  - f84r, the arches of the canopy: labels 4, 8, 10, 11 (`okedy`, `otedy`, `okolshy`, `otoly`).
  - f77v, pipes at the top: the first four labels of the page (`okain`, `otol`, `olkeedal`, `otolor`). f77r: labels 3, 5, 6 at the outlets of one pipe (`otedy`, `otol`, `dchdy`).
  - f68r1, the field of stars: seven stars have a word that is elsewhere a label of something else (`otcheody`, `otchdy`, `otol`, `otor`, `okoldy`, `ykchdy`, `otochedy`).
  - Rosettes: in the sectors of the lower rosette six of the eight labels 109 to 116 carry a repeated word (`okolar`, `okchdy`, `ykedy`, `oteedy`, `otedy`, `okar`); at the outlets of the upper rosette stand side by side `okedy`, `okary`, `opar`.
  - Against that I did not measure how many repeated words would be in such a row by chance; repeated words cover 357 of 1,037 places (34 %).
- **Position in a multi-word label holds** (the transcription sees it, but it is not in `SLOVA.md`): `ary` is six times of six the last word, `arar`, `araly`, `shar`, `dan`, `ches` too; `otar` is six times of six the first word, `oteos`, `otair` too. `okeey ary` stands whole twice (f72r1 at a figure in a tub, f72r2 at a naked figure).
- **Position on the page:** I saw nothing systematic. The only agreement is `oteey`: in the zodiac both times right at the bottom of the outer circle and both times as the first word of a two-word label (f72r3, f72v3). The position in the circle (angle, which circle) I did not measure, only read from thumbnails.

### The same word twice on one page

It is so for 29 words. On one page the word always stands at the same kind of thing (the pages are single-kind), but at a different piece:

| word | page | at what |
|---|---|---|
| `oky` | f99r (no. 4 and 19) | two roots that are not similar to each other: red-brown hanging and yellow with a fan of spikes |
| `okeody` | f102v1 (no. 2 and 3) | two neighbouring roots: a white fan-shaped stump and a pink tuber; they have in common only orange rootlets |
| `daldy` | f75v (no. 11 and 21) | two different women of the same row, each time the first line of the compartment |
| `dal` | f75v (no. 12 and 20) | two different women of the same row, each time the second line of the compartment |
| `oty` | f70v2 (no. 3 and 5) | two women in tubs with one between |
| `otar` | f70v2 (no. 19 and 20), f71v (no. 8 and 14) | on f70v2 two neighbouring figures in tubs; each time with a different second word (`am`, `al`, `ar aly`, `shar`) |
| `otaly` | f73r (no. 1 and 5), f72v3 (no. 29 and 30) | different naked figures; on f72v3 two neighbouring labels |
| `okaly` | f72r2 (no. 9 and 17), f72v3 (no. 8 and 16) | different figures in different circles |
| `okal` | f72r2 (no. 8 and 10) | two figures with one between |
| `ary` | f72r1 (no. 3 and 14) | a naked figure in the outer circle and a figure in a tub in the inner; each time the last word |
| `otal` | f70v1 (no. 10 and 14) | a figure in the outer and in the inner circle |
| `ykey` | f73v (no. 25 and 28) | two lying figures of the same inner circle |
| `oteody` | f73v (no. 2 and 12) | a standing figure at the top and a lying one on the right |
| `cheoldy` | f72v2 (no. 8 and 18) | two pale figures |
| `dair`, `air` | f69r | each time two sections of the perimeter of the same wheel |
| `okar`, `okodar` | f67r2 | `okar` twice the last word of the red text in the outer band; `okodar` at a moon face and in the sector next to it |
| `otedy`, `otchdy`, `okedy`, `okchdy`, `okody`, `oteedy`, `otody`, `opar`, `opchdy`, `opy`, `ytedar` | fRos | different places of the rosettes, each time far apart |

What follows for a key by page: on one page there is one key, so the same word should mean the same thing. On f99r and f102v1 it stands at two roots that do not look like the same thing. For figures it cannot be decided, they are drawn the same. It is few places (two in the pharmaceutical section), but they are the only ones where the page key can be tried directly by eye.

### Words that stand at only one kind of thing across pages

Candidates for real names, from the strongest. None is strong.

| word | occurrences | pages | at what | caveat |
|---|---|---|---|---|
| `okaly` | 5 | f72r2 (2), f72v3 (2), f80r | a naked female figure | in the text on 16 lines; on f72r2 and f72v3 at two different figures |
| `okaldy` | 3 | f72r2, f72v3, f82r | a naked female figure | the same zodiac pages as `okaly` |
| `oty` | 3 | f70v2 (2), f75v | a woman in a tub or in a bath | in the text on 101 lines |
| `okolshy` | 2 | f70v1, f84r | a woman in a tub and a woman in a bath | only two occurrences |
| `ory` | 2 | f72r3, f75v | a naked female figure | only two occurrences |
| `dchol` | 2 | f68r2, f68r3 | one star | the same fold-out folio |
| `otoldy` | 3 | f89r1, f99r, f99v | a root | different roots; the fourth occurrence on the rosettes (fRos.45) I did not see and a root it will not be there |
| `otoky` | 2 | f88r, f99v | a root | different roots |
| `chor` | 2 | f99v, f102v2 | a plant piece | a root and a leaf; in the text on 194 lines |
| 14 words only in the zodiac on two pages | 2 | f70v1 to f73v | a figure in the zodiac | `okalar`, `okaram`, `okealar`, `okydy`, `ocfhhy`, `oeedy`, `oeeodaiin`, `otaiin`, `otalaiin`, `otaldar`, `otaraldy`, `shar`, `ykeedy`, `ypaiin`; the zodiac has only figures, so it says nothing |

- The five words common to the zodiac and the baths at a female figure are the only group where the same word passes between sections and stays at the same kind of thing. Against that stand eight words that pass between the zodiac and the baths from a figure to water, a pipe or the edge of a tub: `otedy`, `otaly`, `otal`, `okeey`, `okaiin`, `oteedy`, `oteey`, `otain`. Seven words common to the zodiac and the baths stand in the baths at a figure, but have one more occurrence at another kind of thing (`otedy`, `okal`, `okol`, `okary`, `okedy`, `otoly`, `olaiin`).
- Of the 45 words that stand in the pharmaceutical section and elsewhere, none stayed at the same kind: 41 have "completely different things" and for four I did not see the second occurrence (`otoldy`, `dam`, `oror`, `osal`).

## Pairs of pages: the same label, a completely different thing

From the words with the verdict "completely different things" I take every two occurrences that are on different pages and at different kinds of things (figures of the zodiac and of the baths are one kind; occurrences without a drawing and unseen I leave out). There are 275 of them for 70 words, on 179 pairs of pages. Five words with that verdict gave no pair, because their second occurrence does not stand at a drawing (`ain`, `doly`, `orary`, `otochedy`, `rary`).

By kinds of things:

| kind × kind | pairs |
|---|---|
| figure × plant | 79 |
| figure × rosette | 42 |
| diagram × figure | 35 |
| figure × water | 29 |
| diagram × plant | 14 |
| rosette × water | 11 |
| plant × water | 10 |
| moon × figure | 10 |
| star × plant | 8 |
| star × figure | 6 |
| diagram × water | 4 |
| diagram × moon | 4 |
| diagram × rosette | 3 |
| plant × rosette | 3 |
| diagram × star | 3 |
| star × water | 3 |
| star × rosette | 2 |
| moon × water | 2 |
| vessel × figure | 2 |
| vessel × plant | 2 |
| moon × plant | 1 |
| moon × vessel | 1 |
| vessel × water | 1 |

Pairs of pages, starting with those with the most words. In parentheses the kind of thing and the locus number on the first and on the second page.

| page | page | words | the words |
|---|---|---|---|
| f67r2 | f69r | 3 | `air` (moon 64 × diagram 10), `air` (moon 64 × diagram 15), `daiin` (moon 56 × diagram 19), `dal` (moon 58 × diagram 19) |
| f70v2 | f99r | 3 | `oky` (figure 6 × plant 4), `oky` (figure 6 × plant 24), `okeoly` (figure 18 × plant 25), `otalam` (figure 25 × plant 13) |
| f70v2 | fRos | 3 | `okody` (figure 12 × rosette 55), `arar` (figure 16 × rosette 71), `otody` (figure 9 × rosette 84), `otody` (figure 9 × rosette 109) |
| f72v1 | fRos | 3 | `okedy` (figure 28 × rosette 24), `okedy` (figure 28 × rosette 104), `odal` (figure 10 × rosette 65), `oteoly` (figure 4 × rosette 115) |
| f73r | f75v | 3 | `otedy` (figure 3 × water 54), `otal` (figure 28 × water 50), `okeey` (figure 10 × water 51) |
| f73r | fRos | 3 | `otedy` (figure 3 × rosette 72), `otedy` (figure 3 × rosette 111), `otedy` (figure 3 × rosette 130), `okary` (figure 23 × rosette 25), `opaiin` (figure 19 × rosette 49) |
| f73v | fRos | 3 | `otedy` (figure 23 × rosette 72), `otedy` (figure 23 × rosette 111), `otedy` (figure 23 × rosette 130), `oteedy` (figure 3 × rosette 63), `oteedy` (figure 3 × rosette 127), `ypal` (figure 32 × rosette 76) |
| f75v | fRos | 3 | `otedy` (water 54 × rosette 72), `otedy` (water 54 × rosette 111), `otedy` (water 54 × rosette 130), `oteey` (water 55 × rosette 61), `ykedy` (figure 35 × rosette 126) |
| f80r | f99r | 3 | `okar` (figure 9 × plant 2), `okary` (figure 5 × plant 11), `okolo` (figure 4 × plant 12) |
| f82v | fRos | 3 | `otedy` (figure 2 × rosette 72), `otedy` (figure 2 × rosette 111), `otedy` (figure 2 × rosette 130), `oteedy` (water 48 × rosette 63), `oteedy` (water 48 × rosette 127), `otedal` (figure 4 × rosette 48) |
| f67r2 | f73v | 2 | `okal` (diagram 22 × figure 27), `ykeody` (diagram 5 × figure 12) |
| f67r2 | f77v | 2 | `okain` (moon 28 × water 1), `otolor` (moon 62 × water 4) |
| f67v1 | f72r2 | 2 | `okal` (diagram 3 × figure 9), `okal` (diagram 3 × figure 11), `ary` (diagram 3 × figure 12) |
| f67v1 | f73v | 2 | `okal` (diagram 3 × figure 27), `okol` (diagram 5 × figure 1) |
| f67v1 | f99v | 2 | `ary` (diagram 3 × plant 5), `dar` (diagram 4 × plant 5) |
| f68r1 | f77r | 2 | `otchdy` (star 23 × figure 49), `otol` (star 25 × water 5) |
| f68r3 | f99r | 2 | `oky` (star 15 × plant 4), `oky` (star 15 × plant 24), `okos` (star 13 × plant 33) |
| f69r | f72r1 | 2 | `okeey` (diagram 8 × figure 16), `char` (diagram 9 × figure 7) |
| f69r | f73r | 2 | `okeey` (diagram 8 × figure 10), `chdy` (diagram 14 × figure 17) |
| f69r | f75v | 2 | `okeey` (diagram 8 × water 51), `dal` (diagram 19 × figure 23), `dal` (diagram 19 × figure 31) |
| f69r | f99r | 2 | `dar` (diagram 7 × plant 35), `otalam` (diagram 19 × plant 13) |
| f70v1 | f99v | 2 | `otaly` (figure 6 × plant 6), `otal` (figure 11 × plant 27), `otal` (figure 16 × plant 27) |
| f70v2 | f88r | 2 | `otaly` (figure 15 × plant 6), `otaldy` (figure 17 × vessel 12) |
| f70v2 | f99v | 2 | `otaly` (figure 15 × plant 6), `otal` (figure 16 × plant 27) |
| f72r2 | f75v | 2 | `otal` (figure 23 × water 50), `okeey` (figure 12 × water 51) |
| f72r2 | f89v2 | 2 | `okam` (figure 25 × plant 2), `otair` (figure 14 × plant 12) |
| f72r2 | f99v | 2 | `otal` (figure 23 × plant 27), `ary` (figure 12 × plant 5) |
| f72r3 | f89r1 | 2 | `okaiin` (figure 12 × plant 14), `ches` (figure 7 × plant 12) |
| f72v3 | f99r | 2 | `oky` (figure 22 × plant 4), `oky` (figure 22 × plant 24), `okary` (figure 27 × plant 11) |
| f72v3 | fRos | 2 | `okary` (figure 27 × rosette 25), `oteey` (figure 14 × rosette 61) |
| f73r | f99r | 2 | `oky` (figure 26 × plant 4), `oky` (figure 26 × plant 24), `okary` (figure 23 × plant 11) |
| f73r | f99v | 2 | `otaly` (figure 1 × plant 6), `otaly` (figure 6 × plant 6), `otal` (figure 28 × plant 27) |
| f73v | f102v2 | 2 | `okol` (figure 1 × plant 7), `okeos` (figure 19 × plant 6) |
| f77r | fRos | 2 | `otedy` (water 3 × rosette 72), `otedy` (water 3 × rosette 111), `otedy` (water 3 × rosette 130), `otchdy` (figure 49 × rosette 50), `otchdy` (figure 49 × rosette 108) |
| f82v | f89r2 | 2 | `okol` (figure 44 × plant 10), `okain` (figure 41 × vessel 29) |
| f84r | fRos | 2 | `otedy` (figure 8 × rosette 72), `otedy` (figure 8 × rosette 111), `otedy` (figure 8 × rosette 130), `okedy` (figure 4 × rosette 24), `okedy` (figure 4 × rosette 104) |
| f57v | f77v | 1 | `olkeedal` (diagram 8 × water 3) |
| f67r2 | f68r3 | 1 | `chky` (diagram 11 × star 15) |
| f67r2 | f70v2 | 1 | `otar` (moon 57 × figure 22), `otar` (moon 57 × figure 23) |
| f67r2 | f71v | 1 | `otar` (moon 57 × figure 9), `otar` (moon 57 × figure 16) |
| f67r2 | f72r2 | 1 | `okal` (diagram 22 × figure 9), `okal` (diagram 22 × figure 11) |
| f67r2 | f72r3 | 1 | `daiin` (moon 56 × figure 9) |
| f67r2 | f72v1 | 1 | `okal` (diagram 22 × figure 16) |
| f67r2 | f72v2 | 1 | `air` (moon 64 × figure 5) |
| f67r2 | f72v3 | 1 | `daiin` (moon 56 × figure 13) |
| f67r2 | f75v | 1 | `dal` (moon 58 × figure 23), `dal` (moon 58 × figure 31) |
| f67r2 | f80r | 1 | `okar` (diagram 3 × figure 9), `okar` (diagram 10 × figure 9) |
| f67r2 | f82r | 1 | `okal` (diagram 22 × figure 36) |
| f67r2 | f82v | 1 | `okain` (moon 28 × figure 41) |
| f67r2 | f88v | 1 | `otar` (moon 57 × plant 4) |
| f67r2 | f89r2 | 1 | `okain` (moon 28 × vessel 29) |
| f67r2 | f99r | 1 | `okar` (diagram 3 × plant 2), `okar` (diagram 10 × plant 2) |
| f67v1 | f101v | 1 | `okol` (diagram 5 × plant 10) |
| f67v1 | f102v2 | 1 | `okol` (diagram 5 × plant 7) |
| f67v1 | f72r1 | 1 | `ary` (diagram 3 × figure 4), `ary` (diagram 3 × figure 16) |
| f67v1 | f72v1 | 1 | `okal` (diagram 3 × figure 16) |
| f67v1 | f78r | 1 | `dar` (diagram 4 × water 44) |
| f67v1 | f82r | 1 | `okal` (diagram 3 × figure 36) |
| f67v1 | f82v | 1 | `okol` (diagram 5 × figure 44) |
| f67v1 | f88r | 1 | `okol` (diagram 5 × plant 15) |
| f67v1 | f89r2 | 1 | `okol` (diagram 5 × plant 10) |
| f67v1 | f99r | 1 | `dar` (diagram 4 × plant 35) |
| f67v1 | fRos | 1 | `ary` (diagram 3 × rosette 73) |
| f67v2 | f68r1 | 1 | `otchdy` (diagram 1 × star 23) |
| f67v2 | f77r | 1 | `otchdy` (diagram 1 × figure 49) |
| f67v2 | f99v | 1 | `sary` (diagram 20 × plant 17) |
| f67v2 | fRos | 1 | `otchdy` (diagram 1 × rosette 50), `otchdy` (diagram 1 × rosette 108) |
| f68r1 | f100v | 1 | `ykchdy` (star 29 × plant 7) |
| f68r1 | f101v | 1 | `otol` (star 25 × plant 3) |
| f68r1 | f72v3 | 1 | `otcheody` (star 10 × figure 6) |
| f68r1 | f77v | 1 | `otol` (star 25 × water 2) |
| f68r1 | f82v | 1 | `okoldy` (star 28 × water 45) |
| f68r1 | f88r | 1 | `otor` (star 26 × plant 24) |
| f68r1 | f99v | 1 | `otor` (star 26 × plant 3) |
| f68r1 | fRos | 1 | `otchdy` (star 23 × rosette 50), `otchdy` (star 23 × rosette 108) |
| f68r2 | f69r | 1 | `odair` (star 25 × diagram 6) |
| f68r2 | f89r1 | 1 | `chol` (star 25 × plant 12) |
| f68r3 | f70v2 | 1 | `oky` (star 15 × figure 6) |
| f68r3 | f72v3 | 1 | `oky` (star 15 × figure 22) |
| f68r3 | f73r | 1 | `oky` (star 15 × figure 26) |
| f68r3 | f73v | 1 | `oky` (star 15 × figure 25) |
| f69r | f100r | 1 | `char` (diagram 9 × plant 5) |
| f69r | f70v1 | 1 | `araly` (diagram 17 × figure 15) |
| f69r | f70v2 | 1 | `otalam` (diagram 19 × figure 25) |
| f69r | f71r | 1 | `oteos` (diagram 5 × figure 2) |
| f69r | f71v | 1 | `char` (diagram 9 × figure 2) |
| f69r | f72r2 | 1 | `okeey` (diagram 8 × figure 12) |
| f69r | f72r3 | 1 | `daiin` (diagram 19 × figure 9) |
| f69r | f72v1 | 1 | `okeey` (diagram 8 × figure 25) |
| f69r | f72v2 | 1 | `air` (diagram 10 × figure 5), `air` (diagram 15 × figure 5) |
| f69r | f72v3 | 1 | `daiin` (diagram 19 × figure 13) |
| f69r | f78r | 1 | `dar` (diagram 7 × water 44) |
| f69r | f99v | 1 | `dar` (diagram 7 × plant 5) |
| f70v1 | f100r | 1 | `otear` (figure 17 × plant 3) |
| f70v1 | f75v | 1 | `otal` (figure 11 × water 50), `otal` (figure 16 × water 50) |
| f70v1 | f84r | 1 | `otaly` (figure 6 × water 47) |
| f70v1 | f88r | 1 | `otaly` (figure 6 × plant 6) |
| f70v2 | f101v | 1 | `otaldy` (figure 17 × plant 2) |
| f70v2 | f102v2 | 1 | `okody` (figure 12 × plant 10) |
| f70v2 | f75v | 1 | `otal` (figure 16 × water 50) |
| f70v2 | f84r | 1 | `otaly` (figure 15 × water 47) |
| f70v2 | f88v | 1 | `otar` (figure 22 × plant 4), `otar` (figure 23 × plant 4) |
| f71r | fRos | 1 | `arar` (figure 2 × rosette 71) |
| f71v | f100r | 1 | `char` (figure 2 × plant 5) |
| f71v | f101v | 1 | `arom` (figure 2 × plant 11) |
| f71v | f88v | 1 | `otar` (figure 9 × plant 4), `otar` (figure 16 × plant 4) |
| f71v | f89r1 | 1 | `dan` (figure 10 × plant 14) |
| f71v | fRos | 1 | `okolar` (figure 4 × rosette 124) |
| f72r1 | f100r | 1 | `char` (figure 7 × plant 5) |
| f72r1 | f75v | 1 | `okeey` (figure 16 × water 51) |
| f72r1 | f99v | 1 | `ary` (figure 4 × plant 5), `ary` (figure 16 × plant 5) |
| f72r1 | fRos | 1 | `ary` (figure 4 × rosette 73), `ary` (figure 16 × rosette 73) |
| f72r2 | fRos | 1 | `ary` (figure 12 × rosette 73) |
| f72r3 | f75v | 1 | `oteey` (figure 9 × water 55) |
| f72r3 | f83v | 1 | `okaiin` (figure 12 × water 35) |
| f72r3 | f88v | 1 | `okaiin` (figure 12 × plant 14) |
| f72r3 | f89v1 | 1 | `olaiin` (figure 24 × plant 23) |
| f72r3 | fRos | 1 | `oteey` (figure 9 × rosette 61) |
| f72v1 | f75v | 1 | `okeey` (figure 25 × water 51) |
| f72v1 | f99r | 1 | `okeoly` (figure 5 × plant 25) |
| f72v2 | f102v1 | 1 | `okeody` (figure 15 × plant 2), `okeody` (figure 15 × plant 3) |
| f72v2 | f83v | 1 | `okaiin` (figure 21 × water 35) |
| f72v2 | f88v | 1 | `okaiin` (figure 21 × plant 14) |
| f72v2 | f89r1 | 1 | `okaiin` (figure 21 × plant 14) |
| f72v3 | f101v | 1 | `otoly` (figure 10 × plant 8) |
| f72v3 | f75v | 1 | `oteey` (figure 14 × water 55) |
| f72v3 | f84r | 1 | `otaly` (figure 32 × water 47) |
| f72v3 | f88r | 1 | `otaly` (figure 32 × plant 6) |
| f72v3 | f89v2 | 1 | `okam` (figure 4 × plant 2) |
| f72v3 | f99v | 1 | `otaly` (figure 32 × plant 6) |
| f73r | f100r | 1 | `okeeos` (figure 32 × plant 16) |
| f73r | f102v1 | 1 | `okeody` (figure 7 × plant 2), `okeody` (figure 7 × plant 3) |
| f73r | f102v2 | 1 | `okeos` (figure 20 × plant 6) |
| f73r | f77r | 1 | `otedy` (figure 3 × water 3) |
| f73r | f84r | 1 | `otaly` (figure 1 × water 47), `otaly` (figure 6 × water 47) |
| f73r | f88r | 1 | `otaly` (figure 1 × plant 6), `otaly` (figure 6 × plant 6) |
| f73v | f101v | 1 | `okol` (figure 1 × plant 10) |
| f73v | f102v1 | 1 | `okeody` (figure 6 × plant 2), `okeody` (figure 6 × plant 3) |
| f73v | f75v | 1 | `otedy` (figure 23 × water 54) |
| f73v | f77r | 1 | `otedy` (figure 23 × water 3) |
| f73v | f82v | 1 | `oteedy` (figure 3 × water 48) |
| f73v | f88r | 1 | `okol` (figure 1 × plant 15) |
| f73v | f89r2 | 1 | `okol` (figure 1 × plant 10) |
| f73v | f89v2 | 1 | `sheol` (figure 7 × plant 5) |
| f73v | f99r | 1 | `oky` (figure 25 × plant 4), `oky` (figure 25 × plant 24) |
| f75v | f101v | 1 | `otoly` (figure 37 × plant 8) |
| f75v | f82v | 1 | `otedy` (water 54 × figure 2) |
| f75v | f84r | 1 | `otedy` (water 54 × figure 8) |
| f75v | f88r | 1 | `dary` (figure 30 × plant 14) |
| f75v | f99v | 1 | `otal` (water 50 × plant 27) |
| f77r | f100v | 1 | `dchdy` (water 6 × plant 8) |
| f77r | f101v | 1 | `otol` (water 5 × plant 3) |
| f77r | f82v | 1 | `otedy` (water 3 × figure 2) |
| f77r | f84r | 1 | `otedy` (water 3 × figure 8) |
| f77v | f101v | 1 | `otol` (water 2 × plant 3) |
| f77v | f82v | 1 | `okain` (water 1 × figure 41) |
| f77v | f89r2 | 1 | `okain` (water 1 × vessel 29) |
| f78r | f83v | 1 | `okchdy` (water 2 × figure 34) |
| f78r | f99r | 1 | `dar` (water 44 × plant 35) |
| f78r | f99v | 1 | `dar` (water 44 × plant 5) |
| f78r | fRos | 1 | `okchdy` (water 2 × rosette 90), `okchdy` (water 2 × rosette 125) |
| f80r | f99v | 1 | `olky` (figure 7 × plant 30) |
| f80r | fRos | 1 | `okary` (figure 5 × rosette 25) |
| f82r | f89v1 | 1 | `olaiin` (figure 44 × plant 23) |
| f82r | f99r | 1 | `okor` (figure 34 × plant 8) |
| f82v | f101v | 1 | `okol` (figure 44 × plant 10) |
| f82v | f102v2 | 1 | `okol` (figure 44 × plant 7) |
| f82v | f88r | 1 | `okol` (figure 44 × plant 15) |
| f83v | f88v | 1 | `okaiin` (water 35 × plant 14) |
| f83v | f89r1 | 1 | `okaiin` (water 35 × plant 14) |
| f83v | fRos | 1 | `okchdy` (figure 34 × rosette 90), `okchdy` (figure 34 × rosette 125) |
| f84r | f101v | 1 | `otoly` (figure 11 × plant 8) |
| f84r | f88r | 1 | `otaly` (water 47 × plant 6) |
| f84r | f99v | 1 | `otaly` (water 47 × plant 6) |
| f88r | f101v | 1 | `otaldy` (vessel 12 × plant 2) |
| f89v2 | f102v2 | 1 | `otory` (vessel 11 × plant 8) |
| fRos | f102v2 | 1 | `okody` (rosette 55 × plant 10) |
| fRos | f99r | 1 | `okary` (rosette 25 × plant 11) |
| fRos | f99v | 1 | `ary` (rosette 73 × plant 5) |

## Gallery

Each picture: all occurrences of the word that have a rectangle, the label in a red frame, under the crop a thumbnail of the scan with the position, locus, label number, the whole label, the type of locus and the section.

### otedy (10×): completely different things

![otedy: 10 occurrences, completely different things](../../images/popisky_opakovane/10_otedy.jpg)

### otaly (9×): completely different things

![otaly: 9 occurrences, completely different things](../../images/popisky_opakovane/09_otaly.jpg)

### oky (8×): completely different things

![oky: 8 occurrences, completely different things](../../images/popisky_opakovane/08_oky.jpg)

### okal (7×): completely different things

![okal: 7 occurrences, completely different things](../../images/popisky_opakovane/07_okal.jpg)

### okol (7×): completely different things

![okol: 7 occurrences, completely different things](../../images/popisky_opakovane/07_okol.jpg)

### otal (7×): completely different things

![otal: 7 occurrences, completely different things](../../images/popisky_opakovane/07_otal.jpg)

### ary (6×): completely different things

![ary: 6 occurrences, completely different things](../../images/popisky_opakovane/06_ary.jpg)

### okeey (6×): completely different things

![okeey: 6 occurrences, completely different things](../../images/popisky_opakovane/06_okeey.jpg)

### otar (6×): completely different things

![otar: 6 occurrences, completely different things](../../images/popisky_opakovane/06_otar.jpg)

### otchdy (6×): completely different things

![otchdy: 6 occurrences, completely different things](../../images/popisky_opakovane/06_otchdy.jpg)

### air (5×): completely different things

![air: 5 occurrences, completely different things](../../images/popisky_opakovane/05_air.jpg)

### daiin (5×): completely different things

![daiin: 5 occurrences, completely different things](../../images/popisky_opakovane/05_daiin.jpg)

### dar (5×): completely different things

![dar: 5 occurrences, completely different things](../../images/popisky_opakovane/05_dar.jpg)

### okaiin (5×): completely different things

![okaiin: 5 occurrences, completely different things](../../images/popisky_opakovane/05_okaiin.jpg)

### okaly (5×): same kind of thing

![okaly: 5 occurrences, same kind of thing](../../images/popisky_opakovane/05_okaly.jpg)

### okar (5×): completely different things

![okar: 5 occurrences, completely different things](../../images/popisky_opakovane/05_okar.jpg)

### okary (5×): completely different things

![okary: 5 occurrences, completely different things](../../images/popisky_opakovane/05_okary.jpg)

### okeody (5×): completely different things

![okeody: 5 occurrences, completely different things](../../images/popisky_opakovane/05_okeody.jpg)

### otol (5×): completely different things

![otol: 5 occurrences, completely different things](../../images/popisky_opakovane/05_otol.jpg)

### char (4×): completely different things

![char: 4 occurrences, completely different things](../../images/popisky_opakovane/04_char.jpg)

### dal (4×): completely different things

![dal: 4 occurrences, completely different things](../../images/popisky_opakovane/04_dal.jpg)

### okain (4×): completely different things

![okain: 4 occurrences, completely different things](../../images/popisky_opakovane/04_okain.jpg)

### okchdy (4×): completely different things

![okchdy: 4 occurrences, completely different things](../../images/popisky_opakovane/04_okchdy.jpg)

### okedy (4×): completely different things

![okedy: 4 occurrences, completely different things](../../images/popisky_opakovane/04_okedy.jpg)

### okody (4×): completely different things

![okody: 4 occurrences, completely different things](../../images/popisky_opakovane/04_okody.jpg)

### oteedy (4×): completely different things

![oteedy: 4 occurrences, completely different things](../../images/popisky_opakovane/04_oteedy.jpg)

### oteey (4×): completely different things

![oteey: 4 occurrences, completely different things](../../images/popisky_opakovane/04_oteey.jpg)

### otoldy (4×): same kind of thing

![otoldy: 4 occurrences, same kind of thing](../../images/popisky_opakovane/04_otoldy.jpg)

### otoly (4×): completely different things

![otoly: 4 occurrences, completely different things](../../images/popisky_opakovane/04_otoly.jpg)

### arar (3×): completely different things

![arar: 3 occurrences, completely different things](../../images/popisky_opakovane/03_arar.jpg)

### chdy (3×): completely different things

![chdy: 3 occurrences, completely different things](../../images/popisky_opakovane/03_chdy.jpg)

### dary (3×): completely different things

![dary: 3 occurrences, completely different things](../../images/popisky_opakovane/03_dary.jpg)

### okaldy (3×): same kind of thing

![okaldy: 3 occurrences, same kind of thing](../../images/popisky_opakovane/03_okaldy.jpg)

### okam (3×): completely different things

![okam: 3 occurrences, completely different things](../../images/popisky_opakovane/03_okam.jpg)

### okeoly (3×): completely different things

![okeoly: 3 occurrences, completely different things](../../images/popisky_opakovane/03_okeoly.jpg)

### okeos (3×): completely different things

![okeos: 3 occurrences, completely different things](../../images/popisky_opakovane/03_okeos.jpg)

### okor (3×): completely different things

![okor: 3 occurrences, completely different things](../../images/popisky_opakovane/03_okor.jpg)

### olaiin (3×): completely different things

![olaiin: 3 occurrences, completely different things](../../images/popisky_opakovane/03_olaiin.jpg)

### ols (3×): similar

![ols: 3 occurrences, similar](../../images/popisky_opakovane/03_ols.jpg)

### otalam (3×): completely different things

![otalam: 3 occurrences, completely different things](../../images/popisky_opakovane/03_otalam.jpg)

### otaldy (3×): completely different things

![otaldy: 3 occurrences, completely different things](../../images/popisky_opakovane/03_otaldy.jpg)

### otody (3×): completely different things

![otody: 3 occurrences, completely different things](../../images/popisky_opakovane/03_otody.jpg)

### otor (3×): completely different things

![otor: 3 occurrences, completely different things](../../images/popisky_opakovane/03_otor.jpg)

### oty (3×): same kind of thing

![oty: 3 occurrences, same kind of thing](../../images/popisky_opakovane/03_oty.jpg)

### qokal (3×): cannot be told

![qokal: 3 occurrences, cannot be told](../../images/popisky_opakovane/03_qokal.jpg)

### ain (2×): completely different things

![ain: 2 occurrences, completely different things](../../images/popisky_opakovane/02_ain.jpg)

### araly (2×): completely different things

![araly: 2 occurrences, completely different things](../../images/popisky_opakovane/02_araly.jpg)

### arom (2×): completely different things

![arom: 2 occurrences, completely different things](../../images/popisky_opakovane/02_arom.jpg)

### cheoldy (2×): same kind of thing

![cheoldy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_cheoldy.jpg)

### ches (2×): completely different things

![ches: 2 occurrences, completely different things](../../images/popisky_opakovane/02_ches.jpg)

### chky (2×): completely different things

![chky: 2 occurrences, completely different things](../../images/popisky_opakovane/02_chky.jpg)

### chol (2×): completely different things

![chol: 2 occurrences, completely different things](../../images/popisky_opakovane/02_chol.jpg)

### chor (2×): same kind of thing

![chor: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_chor.jpg)

### dair (2×): same kind of thing

![dair: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_dair.jpg)

### daldy (2×): same kind of thing

![daldy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_daldy.jpg)

### dam (2×): cannot be told

![dam: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_dam.jpg)

### dan (2×): completely different things

![dan: 2 occurrences, completely different things](../../images/popisky_opakovane/02_dan.jpg)

### darol (2×): similar

![darol: 2 occurrences, similar](../../images/popisky_opakovane/02_darol.jpg)

### dchdy (2×): completely different things

![dchdy: 2 occurrences, completely different things](../../images/popisky_opakovane/02_dchdy.jpg)

### dchol (2×): same kind of thing

![dchol: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_dchol.jpg)

### doly (2×): completely different things

![doly: 2 occurrences, completely different things](../../images/popisky_opakovane/02_doly.jpg)

### ocfhhy (2×): same kind of thing

![ocfhhy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_ocfhhy.jpg)

### odair (2×): completely different things

![odair: 2 occurrences, completely different things](../../images/popisky_opakovane/02_odair.jpg)

### odal (2×): completely different things

![odal: 2 occurrences, completely different things](../../images/popisky_opakovane/02_odal.jpg)

### oeedy (2×): same kind of thing

![oeedy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_oeedy.jpg)

### oeeodaiin (2×): same kind of thing

![oeeodaiin: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_oeeodaiin.jpg)

### okalar (2×): same kind of thing

![okalar: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_okalar.jpg)

### okaram (2×): same kind of thing

![okaram: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_okaram.jpg)

### okchy (2×): cannot be told

![okchy: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_okchy.jpg)

### okealar (2×): same kind of thing

![okealar: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_okealar.jpg)

### okeeos (2×): completely different things

![okeeos: 2 occurrences, completely different things](../../images/popisky_opakovane/02_okeeos.jpg)

### okodar (2×): similar

![okodar: 2 occurrences, similar](../../images/popisky_opakovane/02_okodar.jpg)

### okolar (2×): completely different things

![okolar: 2 occurrences, completely different things](../../images/popisky_opakovane/02_okolar.jpg)

### okoldy (2×): completely different things

![okoldy: 2 occurrences, completely different things](../../images/popisky_opakovane/02_okoldy.jpg)

### okolo (2×): completely different things

![okolo: 2 occurrences, completely different things](../../images/popisky_opakovane/02_okolo.jpg)

### okolshy (2×): same kind of thing

![okolshy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_okolshy.jpg)

### okos (2×): completely different things

![okos: 2 occurrences, completely different things](../../images/popisky_opakovane/02_okos.jpg)

### okydy (2×): same kind of thing

![okydy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_okydy.jpg)

### olkeedal (2×): completely different things

![olkeedal: 2 occurrences, completely different things](../../images/popisky_opakovane/02_olkeedal.jpg)

### olky (2×): completely different things

![olky: 2 occurrences, completely different things](../../images/popisky_opakovane/02_olky.jpg)

### opaiin (2×): completely different things

![opaiin: 2 occurrences, completely different things](../../images/popisky_opakovane/02_opaiin.jpg)

### opal (2×): cannot be told

![opal: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_opal.jpg)

### opar (2×): cannot be told

![opar: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_opar.jpg)

### opchdy (2×): cannot be told

![opchdy: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_opchdy.jpg)

### opy (2×): cannot be told

![opy: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_opy.jpg)

### orary (2×): completely different things

![orary: 2 occurrences, completely different things](../../images/popisky_opakovane/02_orary.jpg)

### oror (2×): cannot be told

![oror: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_oror.jpg)

### ory (2×): same kind of thing

![ory: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_ory.jpg)

### osal (2×): cannot be told

![osal: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_osal.jpg)

### otaiin (2×): same kind of thing

![otaiin: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_otaiin.jpg)

### otain (2×): similar

![otain: 2 occurrences, similar](../../images/popisky_opakovane/02_otain.jpg)

### otair (2×): completely different things

![otair: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otair.jpg)

### otalaiin (2×): same kind of thing

![otalaiin: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_otalaiin.jpg)

### otaldar (2×): same kind of thing

![otaldar: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_otaldar.jpg)

### otaraldy (2×): same kind of thing

![otaraldy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_otaraldy.jpg)

### otcheody (2×): completely different things

![otcheody: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otcheody.jpg)

### otear (2×): completely different things

![otear: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otear.jpg)

### otedal (2×): completely different things

![otedal: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otedal.jpg)

### oteody (2×): same kind of thing

![oteody: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_oteody.jpg)

### oteoly (2×): completely different things

![oteoly: 2 occurrences, completely different things](../../images/popisky_opakovane/02_oteoly.jpg)

### oteos (2×): completely different things

![oteos: 2 occurrences, completely different things](../../images/popisky_opakovane/02_oteos.jpg)

### otochedy (2×): completely different things

![otochedy: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otochedy.jpg)

### otoky (2×): same kind of thing

![otoky: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_otoky.jpg)

### otolor (2×): completely different things

![otolor: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otolor.jpg)

### otory (2×): completely different things

![otory: 2 occurrences, completely different things](../../images/popisky_opakovane/02_otory.jpg)

### rary (2×): completely different things

![rary: 2 occurrences, completely different things](../../images/popisky_opakovane/02_rary.jpg)

### sary (2×): completely different things

![sary: 2 occurrences, completely different things](../../images/popisky_opakovane/02_sary.jpg)

### shar (2×): same kind of thing

![shar: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_shar.jpg)

### sheey (2×): cannot be told

![sheey: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_sheey.jpg)

### sheol (2×): completely different things

![sheol: 2 occurrences, completely different things](../../images/popisky_opakovane/02_sheol.jpg)

### ykaly (2×): cannot be told

![ykaly: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_ykaly.jpg)

### ykchdy (2×): completely different things

![ykchdy: 2 occurrences, completely different things](../../images/popisky_opakovane/02_ykchdy.jpg)

### ykedy (2×): completely different things

![ykedy: 2 occurrences, completely different things](../../images/popisky_opakovane/02_ykedy.jpg)

### ykeedy (2×): same kind of thing

![ykeedy: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_ykeedy.jpg)

### ykees (2×): cannot be told

![ykees: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_ykees.jpg)

### ykeody (2×): completely different things

![ykeody: 2 occurrences, completely different things](../../images/popisky_opakovane/02_ykeody.jpg)

### ykey (2×): same kind of thing

![ykey: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_ykey.jpg)

### ypaiin (2×): same kind of thing

![ypaiin: 2 occurrences, same kind of thing](../../images/popisky_opakovane/02_ypaiin.jpg)

### ypal (2×): completely different things

![ypal: 2 occurrences, completely different things](../../images/popisky_opakovane/02_ypal.jpg)

### ytal (2×): cannot be told

![ytal: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_ytal.jpg)

### ytedar (2×): cannot be told

![ytedar: 2 occurrences, cannot be told](../../images/popisky_opakovane/02_ytedar.jpg)

## What I am unsure about

- **What the label belongs to.** In the zodiac the label stands between two figures and it cannot be said which one it belongs to; for the verdict it does not matter (both are figures), for "in a tub, or naked" it does. In the baths the labels stand at the edge of a tub with a group of women (`otedy`, `oteey`, `otal` on f75v; `otain` on f81v) and may belong to the tub, the water or the women: the transcription records them as "at a pipe, tub or water", and I kept to that. If they belonged to the women, the pairs "figure × water" for `otal`, `okeey`, `oteey` and `otain` would disappear; of those four "completely different" would remain only for `otal` and `okeey`, which have a root and a diagram band as well.
- **Figure, or star.** Every figure of the zodiac holds a star. If the label names the star, then the words common to the field of stars and the zodiac (`oky`, `otcheody`) do not stand at different things. I count them as different.
- **Rosettes.** For 34 occurrences on fRos it mostly cannot be determined what the label belongs to (band, sector, tower, outlet). The verdict "completely different" for words that have one occurrence on the rosettes and another elsewhere rests on there being no figures, stars or roots on the rosettes. Four words only from the rosettes (`opar`, `opy`, `opchdy`, `ytedar`) have "cannot be told".
- **The 18 unseen occurrences.** Without a rectangle and unseen: 12 on fRos, 2 on f72v3, 2 on f116v, one each on f65r and f101v. Eight occurrences on f66r I saw only on the whole page (the column of words at the edge of the text, no drawing). The unseen touch 18 words; for eight of them the verdict "cannot be told" is only because of that. For `otoldy` the fourth occurrence (fRos.45) would most likely change the verdict to "completely different".
- **A diagram band is not a thing.** 32 occurrences are text in a band or on the perimeter of a circle (f67r2, f67v1, f69r, f57v). The transcription records them as labels, but they read more like short texts at sectors. The pairs "figure × diagram band" (35) are thus weaker evidence than "figure × root" (79).
- **Pale pages.** On f72r3, f72v2 and f72v3 the drawing is so pale that I recognise the figure, but not her posture or whether she is in a tub.
- **The judging was not blind** and one reader did it once. But I took the kind of thing coarsely (figure, root, star), where it is hard to err; the fine judgements (roots "not similar to each other") are softer.
- **Chance.** The `--chance` check has no planted signal and its null does not keep the page or the section. It says only that the excess of words at one kind is small (36 against 21.4 ± 3.9); it does not say that it is content.
- **What this decides between "general words" and "a key by page".** By eye almost nothing: both readings predict the same word at different things on different pages. Against a page key speak only two places in the pharmaceutical section where the same word on the same page stands at two different roots. It has to be decided by pairs "the same thing, different pages", and those are not here.
