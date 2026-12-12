# Labels and the page key: is there a rule that turns a label of one page into a label of another?

*Observation, 4 and 5 Oct 2026. Suggestion by RemoteFox from 4 Oct (`SIFRA.md`, section "Popisky"): labels are names of things written in a cipher whose key depends on the page. Script `scripts/archive/analysis/label_key.py`, output `data/results/2026-10-05_label_key/label_key_run.txt`. Labels in written form, nothing is merged (`k` and `t`, `ch` and `sh` stay separate, because the key may sit exactly there).*

Run from the `data/` directory: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/label_key.py > label_key_run.txt` (about 5 minutes).

## In brief

- **The rule was not found in any of the five tests.** For measures that would lift a key, the manuscript lies at most +0.9 deviations above shuffled labels. Where it deviates more, it goes against the key: pages share whole words, not words with one part swapped (−1.6 to −6.1).
- **Only a strong form reliably fails:** on every zodiac page the same list of things in the same order, the page key changes the ending and most labels hold to it. Such a key would be found by the test (+49 and +61 deviations, manuscript +0.9), even with an unknown start and direction of the ring.
- **Weaker forms the test does not see.** When only half of the labels hold to the list, or when every ring starts elsewhere and fewer than all hold to it, the check comes out as noise. There the result is "don't know", not "is not".
- **The difference between two pages is not a single substitution** of starts, endings or gallows (`ok` ↔ `ot`). The check would see it if at least half of the labels held to the rule and the rest of the word stayed the same.
- **Plant pairs added nothing:** 40 pairs "the same plant in the pharmaceutical section and in the herbal", mean rank 0.50. The test would notice if at least a quarter of the pairs were genuine and the key changed only the ending.
- **Pages that share a label have nothing in common except the section,** and they are not systematically different either. Shared words are common words of the text (typically 14 occurrences in the text; labels from one page only typically none).
- **Labels carry the preference of their page three times more weakly than the words of its text** (0.13 against 0.34). A key that changed all words of the page equally would give both the same. The exception is the baths.
- **What remains:** a key that changes the whole word and leaves nothing of it standing, over a list of things that is different on every page. That can be neither confirmed nor refuted from the labels alone; it would need pairs where we know for sure that it is the same thing.

## What was tried

The hypothesis says there is a rule f(label, page A, page B). To be able to search for it, we need to know which two labels are the same thing. We know that in only two places and both are uncertain: in the zodiac (whether it is the same list on every page) and with plants drawn twice (whether the pairs are genuine). Hence five tests from different sides.

**Planted keys.** A fixed list of thirty things is written on every zodiac page with the page key over the eight most common endings. Two forms of the key: a permutation of endings drawn for every page; a page step along one secret circle of endings. Only a part of the labels holds to the list (100, 70, 50, 25 %), the rest are random labels of that page. Opposite check: labels composed randomly from the preference of the page (start, core and ending each taken from a random label of that page).

### 1. Zodiac: the same place on two pages

Twelve pages, 15 or 30 figures in rings, 34 pairs of pages of equal size, 923 places. For seven features of a label (start, first sign of the core, ending, length, first sign, last sign, gallows) it is measured how many bits a feature at a place on one page says about the feature at the same place on the other. Once with the start of rings according to the transcription, once with the best turn and direction for each pair. Null: labels shuffled inside their ring, 200 times; the best turn of the manuscript is compared with the best turn of shuffled pages. In the check only the ending carries the thing (start and core are from a random label of the page) and the start is lost.

| text | ending, start per transcription | ending, best turn |
|---|---|---|
| **manuscript** | 1.301 (1.295 ± 0.024), **+0.3** | 1.606 (1.595 ± 0.013), **+0.9** |
| labels from page preference | −0.1 | −1.6 |
| permutation, 100 %, lost page start | −0.4 | **+48.9** |
| permutation, 70 % | +1.0 | +8.2 |
| permutation, 50 % | −1.3 | +0.7 |
| permutation, 100 %, every ring starts elsewhere | +1.4 | +5.9 |
| permutation, 70 %, every ring elsewhere | +0.9 | +0.8 |
| step along circle, 100 %, lost page start | −1.1 | **+60.9** |
| step along circle, 70 % | −0.3 | +2.1 |
| step along circle, 50 % | +1.7 | +1.4 |
| step along circle, 100 %, every ring elsewhere | +0.4 | +6.7 |
| step along circle, 70 %, every ring elsewhere | −0.5 | +1.0 |

Other features of the manuscript (deviations, start per transcription / best turn): start +0.8 / −0.1; first sign of core −0.7 / −0.8; length −0.9 / +0.1; first sign +0.9 / −0.5; last sign +1.0 / +0.1; gallows −0.1 / −1.7. Fourteen numbers, the largest −1.7.

**Reading.** A full key over a common list would be visible from afar. But the strength falls fast: at 70 % there remains +8 or +2, at 50 % nothing, and when every ring starts in its own way, even 70 % is enough to lose it.

### 2. Is the difference of two pages a single substitution?

A word is split into one part and a remainder (parts: start, core, ending, first gallows). For two pages all pairs of labels with the same remainder are taken. It is counted how many of them have the part the same (the same word), how many are explained by the best single substitution of the part between those two pages (each value to one value; permutation and step along the circle are special cases), and how much more that is than "each value is itself". Null: values of the part dealt anew among the labels of the page by swaps that leave the words of the page different, 100 times. The gain is a share of pairs.

| text, part | pairs | same (dealt) | substitution gain (dealt) | deviation |
|---|---|---|---|---|
| **zodiac**, ending | 413 | 58 (47.4) | 0.281 (0.314 ± 0.021) | **−1.6** |
| zodiac, start | 83 | 58 (42.5) | 0.108 (0.233 ± 0.061) | −2.1 |
| zodiac, gallows | 132 | 51 (44.7) | 0.280 (0.323 ± 0.046) | −0.9 |
| pharmaceutical, ending | 108 | 17 (14.8) | 0.528 (0.523 ± 0.049) | +0.1 |
| baths, ending | 78 | 10 (8.9) | 0.385 (0.393 ± 0.042) | −0.2 |
| astronomy and cosmology, ending | 129 | 21 (13.0) | 0.271 (0.333 ± 0.033) | −1.9 |
| **all pages** (43, 903 pairs of pages), ending | 2,777 | 367 (299.8) | 0.336 (0.360 ± 0.010) | **−2.5** |
| all pages, start | 620 | 367 (229.0) | 0.229 (0.380 ± 0.025) | −6.1 |
| all pages, gallows | 733 | 285 (244.0) | 0.300 (0.354 ± 0.022) | −2.5 |
| labels from page preference, ending | 161 | 22 (19.4) | 0.329 (0.347 ± 0.028) | −0.6 |
| planted permutation of endings, 100 % | 1,336 | 165 | 0.774 (0.273 ± 0.011) | **+46.7** |
| permutation, 50 % | 520 | 76 | 0.602 (0.429 ± 0.019) | +9.2 |
| permutation, 25 % | 268 | 58 | 0.410 (0.460 ± 0.024) | −2.0 |
| planted step along circle, 100 % | 1,444 | 211 | 0.654 (0.268 ± 0.010) | **+40.2** |
| step along circle, 50 % | 443 | 69 | 0.657 (0.507 ± 0.021) | +7.2 |
| step along circle, 25 % | 239 | 40 | 0.515 (0.500 ± 0.028) | +0.5 |

**Reading.** In the manuscript the deviation goes down everywhere: pages share whole words more often than the dealing gives (367 against 300), and related words (same remainder, different ending) are explained by a single substitution worse than randomly dealt ones. That is the picture of a stock of words from which pages take, not of renaming. The check sees a substitution down to half of the labels; a quarter no longer.

**Cores.** The line for the core in the output is (zodiac −0.8, all pages −3.7), but it has no planted check and excludes nothing. A key over cores would need a table of hundreds of cores for every page, and a page has thirty; 79 % of cores stand among the labels of their page only once.

**The same by a measure from the text (H17).** Endings of two halves of a section paired by company (start and first sign of the core), as `group_keys.py` did for sheets. Zodiac 173 and 156 labels, seven endings: manuscript −1.3, planted turn +0.1. Pharmaceutical +0.7 and −0.6; astronomy −1.6 and −1.0; baths one ending. **This measure has no power on labels** (it does not see a planted key) and says nothing.

### 3. Plants drawn twice

29 pairs from the literature (5 strong, 24 weak, `docs/reserse/pharma_herbal_matches.md`) and 11 pairs determined from pictures only (`data/plants/rating/labels.tsv`). The rank of the herbal page of the plant among all herbal pages by the word nearest to the label (0 nearest, 0.5 no relation), with the parts that a page key could change left free. Null: a random herbal page instead of the genuine one, 4,000 times.

| form of the word | strong (5) | weak (24) | from pictures (11) | all (40) |
|---|---|---|---|---|
| as written | 0.261 (p 0.023) | 0.527 | 0.546 | 0.499 (p 0.49) |
| ending free | 0.408 | 0.497 | 0.581 | 0.509 (p 0.59) |
| start free | 0.473 | 0.505 | 0.526 | 0.507 (p 0.57) |
| start and ending free | 0.442 | 0.489 | 0.540 | 0.497 (p 0.47) |
| gallows free | 0.224 (p 0.009) | 0.442 (p 0.14) | 0.545 | 0.443 (p 0.09) |

Check (a label with a different ending written into a herbal page for some of the pairs, form "ending free", 40 trials): 40 genuine out of 40 found always, 20 always, 10 in 98 %, 5 in 22 %.

**Reading.** Freeing the ending or the start does not raise the similarity, rather it destroys it for strong pairs (0.26 → 0.41 to 0.47): what resembles in the five strong pairs is the written shape, as I4 says. Twenty numbers, two below 0.05, both at the five strong pairs, four of which once inspired the test. Each pair links a different pair of pages, so a free rule for a pair of pages cannot be learned from the pairs; only narrow families ("only the ending differs") can be tried.

### 4. The same label on two pages: how do those pages differ?

1,037 label words on 54 pages, 801 distinct; 111 words stand on two or more pages. There are 265 pairs of pages sharing a word (377 sharings); with another kind of thing 210 pairs (285 sharings). Every property of a pair of pages is averaged over the sharing pairs with the number of shared words as weight. Null: label words dealt among all places, and among places of their section, 200 times.

| property of a pair of pages | sharing pairs | dealt among all places | dealt within section |
|---|---|---|---|
| same section | 0.244 | 0.189 ± 0.018 (+3.0) | 0.264 ± 0.009 (−2.2) |
| same hand | 0.438 | +0.4 | −1.1 |
| same quire | 0.130 | +2.0 | −0.5 |
| same sheet | 0.111 | +2.2 | +0.2 |
| endings of the text (cosine, 262 pairs) | 0.712 | −1.1 | −1.4 |
| 20 most common words of the text (262 pairs) | 0.075 | +2.3 | +1.4 |
| first signs of lines (87 pairs) | 0.622 | +2.0 | +2.1 |
| extra signs before lines (25 pairs) | 0.604 | 0.0 | −0.1 |

For pairs where the word stands at another kind of thing: same section +0.2 / −0.3; hand −1.4 / −0.1; quire +0.8 / +0.2; sheet +0.3 / +0.3; endings of the text −2.5 / −1.5; most common words +1.3 / +0.7; first signs of lines +1.3 / +1.4; extra signs −0.1 / −0.2 (21 pairs).

Two numbers side by side:

- **They rather share less than by chance.** 377 sharings against 432.8 ± 15.8 when dealt among all places and 414.5 ± 13.9 within the section; with another kind of thing 285 against 353.2 ± 15.8 and 307.9 ± 10.1. So "the same word at different things" is not more than the common stock of words gives; it is a little less.
- **Shared words are common words of the text.** A word that is a label on two or more pages stands in the rest of the text typically 14 times and only 8 % of them are not in the text at all. A word that is a label on a single page is typically not in the text (60 %).

**Reading.** Apart from the section (and that vanishes when dealing within the section), sharing pages have nothing in common, and they are not systematically different either. Sixteen properties times two nulls, the largest deviation +3.0. This test by itself excludes nothing, it only describes; but it fits the reading "general words": the words that are common in the text are shared.

### 5. Do labels carry the preference of their page the same way as its text?

Shares of values of a word part among the labels of a page and in its remaining text, both without the section mean; correlation across pages and values. Null: text dealt among pages of the section, 200 times. Check: instead of labels the same number of words drawn from the text of the page against the rest of that text; that is the number that a key or a preference treating all words of the page alike would give.

| section (pages, labels) | ending: labels | ending: words from text | start | first sign of core | gallows |
|---|---|---|---|---|---|
| zodiac (12, 329) | −0.08 (−0.8) | +0.31 ± 0.07 | +0.42 (+2.4) / +0.16 | −0.03 / +0.20 | −0.20 / +0.32 |
| pharmaceutical (13, 227) | +0.14 (+1.4) | +0.35 ± 0.07 | +0.22 / +0.43 | +0.15 / +0.38 | +0.09 / +0.38 |
| baths (8, 106) | +0.29 (+2.1) | +0.33 ± 0.09 | −0.14 / +0.38 | +0.32 (+2.5) / +0.18 | +0.46 / +0.29 |
| astronomy and cosmology (9, 324) | +0.14 (+1.5) | +0.46 ± 0.10 | +0.01 / +0.64 | +0.09 / +0.37 | −0.21 / +0.46 |
| **all** (43, 1,007) | **+0.127 (+2.4)** | **+0.343 ± 0.060** | +0.12 / +0.44 | +0.11 / +0.29 | −0.01 / +0.34 |

(For the other parts: labels / words from text; in parentheses the deviation from the null, where worth mentioning.) With the text of the other pages of the same sheet instead of the page's own: ending +0.04, others −0.11 to +0.07.

**Reading.** Labels carry the page preference, but weakly: endings +0.13 against +0.34 for words of the text, gallows not at all. Only in the baths are the labels on the level of the text, which fits the fact that the labels there are common words (I13, I14). If the page key changed all its words equally, labels should come out like words from the text. Caveat: labels are a different kind of word than the text (almost all `ok-`/`ot-`, rare cores), and the page preference may sit mainly in the frequent words, which are not usually labels.

## What the test does not see

- **A key over the whole word.** All tests except the first need something of the label to remain standing (the remainder of the word, the core). A key that rewrites the whole word is not seen by any of them.
- **A different list on every page.** The first test stands on the zodiac having the same list in the same order everywhere. If every sign has its own thirty things, there is nothing to align.
- **A key to which fewer than two thirds of the labels hold** (zodiac, alignment), or fewer than half (substitution of a part).
- **Rings that start each elsewhere,** and an order that goes through the rings differently on different pages (pages have rings 19+10+1, 18+12, 20+10, 4+16+10, 5+15+9, 12+11+7). The alignment takes labels in the order of the transcription.
- **A key over cores** (without a check, see above) and a key finer than the page (by the drawing or the place on the page).
- **Plant pairs:** only the family "the name stands on the herbal page and differs by the ending". Whether the name of the plant is in the text of its page at all, the pairs do not tell.
- **Small counts:** 34 pairs of zodiac pages; 5 strong plant pairs; 25 pairs of pages with extra signs; baths 8 pages and 106 labels; the measure from H17 has no power on labels.

## What next

- **Certain pairs "the same thing".** Without them a key over the whole word can be neither confirmed nor refuted. Candidates: zodiac figures with the same attribute on two pages (item (a) in `TODO.md`: go through all 121 repeated labels by eye and for each pair say whether it is the same kind of thing); vessels of the same shape in the pharmaceutical section.
- **The opposite direction:** take things that look the same on the scan (the same vessel, the same root) and ask whether they have labels closer than random pairs from those two pages. On plant pieces it came out 3 of 19 against 4 of 19 (P36); the zodiac and vessels were not tried this way.
- **Alignment by angle.** The transcription carries for every zodiac label the position on the dial. Alignment by angle instead of by order would raise the power where the rings of the pages differ in the number of figures.
