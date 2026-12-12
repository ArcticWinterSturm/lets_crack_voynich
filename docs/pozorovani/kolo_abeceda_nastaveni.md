# Is the wheel on f57v an alphabet of settings?

**Result in one sentence:** the set of signs on the wheel and the set of signs that stand at the edge in the book coincide in 21 types out of 23, and neither chance nor the choice of thresholds explains it; whether the wheel lists exactly "settings" and not simply "full letters" cannot be decided from this data, and the numbers are one sign in favour of the letters.

**Strength:** the agreement of the sets **holds**; the reading "alphabet of settings" is **open**.

RemoteFox's hypothesis (6 Oct 2026) is verbatim in `remotefox_analyza_kola_pokusy.md`, the section "The wheel as an alphabet of settings". The observation arose after looking at the data and the definitions of the test are from the same day, so the first question was how much agreement chance can bear and how much the thresholds can. I received the definitions of the sets in advance and did not change them; what I added beyond them is marked.

## What was measured

- **G, the script inventory:** types of glyphs with at least 100 occurrences in paragraph text (words without noise, nothing is merged, `ch`, `sh`, `ckh`, `i`, `ii`, `iii` are types of their own). 23 types came out: `o e y a d ch l k r n q t sh ii i s p m cth ckh f cph iii`.
- **W, on the wheel:** types standing as a single sign in the 2nd or 4th ring of f57v, in the intersection with G. 12 came out: `o y a d l k r t s p m f`.
- **S, settings:** the union of four sets. Before a line (at least 10 times): `y d t s p`. Before a paragraph (at least 10 times): `k t p f`. Beginning of a label (at least 5% of labels and 1.5 times more often than inside lines): `o y`. End of a word (at least 1% of words): `o y d l r n s m`. The union has 12 types: `o y d l k r n t s p m f`.
- **Measure T:** how many types of G are classified in agreement (in both sets, or in neither).
- **Null:** instead of W a random subset of G of the same size. T depends only on how many types W and S have in common, so the share of subsets with T at least as large is the tail of a hypergeometric distribution and is computed exactly. The second null draws the subset sign by sign without replacement with probability proportional to the frequency of the sign (200,000 draws; the smallest value it can give is 0.0005%).

## The main number

**T = 21 of 23.** W has 12 types, S has 12 types, 11 in common. Two do not agree: `a` is on the wheel and is not a setting, `n` is a setting (17.18% of words end in it) and is not on the wheel.

- Exact null: **p = 0.0098%** (133 subsets of 1,352,078).
- Frequency-weighted null: **p = 0.0035%** (6 draws of 200,000, so only an order of magnitude; more precisely it cannot be said from so many draws).
- If the wheel simply carried the twelve most frequent signs, T = 15 of 23 would come out (exact null 15%). So the agreement is not made by the frequent signs being everywhere: the frequent `e`, `ch` and `q` are not on the wheel and the rare `p`, `m`, `f` are on it.

## Table by glyph

An asterisk means that the sign belongs to the set. For labels the first number is the share of labels starting with the sign, the second the ratio to the inner words of lines. The column "alone" is the fifth set (see below) and is not counted into S.

| glyph | occurrences | ring 2 | ring 4 | W | before a line | before a paragraph | beginning of a label | end of a word | alone | S | agreement |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `o` | 22,076 | 4 | 2 | yes | 0 | 0 | 57.2% ×2.65 * | 2.99% * | 146 (0.66%) | yes | yes |
| `e` | 17,905 | 0 | 0 | | 0 | 0 | 0.8% ×2.46 | 0.24% | 2 (0.01%) | | yes |
| `y` | 15,852 | 4 | 2 | yes | 237 * | 0 | 7.5% ×2.39 * | 41.28% * | 258 (1.63%) | yes | yes |
| `a` | 12,697 | 0 | 1 | yes | 0 | 0 | 6.2% ×1.11 | 0.16% | 6 (0.05%) | | **no** |
| `d` | 11,769 | 4 | 2 | yes | 214 * | 0 | 9.6% ×1.27 | 1.58% * | 46 (0.39%) | yes | yes |
| `ch` | 10,005 | 0 | 0 | | 0 | 0 | 6.6% ×0.35 | 0.05% | 8 (0.08%) | | yes |
| `l` | 9,421 | 4 | 5 | yes | 0 | 0 | 0.8% ×0.21 | 15.78% * | 165 (1.75%) | yes | yes |
| `k` | 9,063 | 4 | 1 | yes | 0 | 34 * | 1.2% ×0.30 | 0.22% | 5 (0.06%) | yes | yes |
| `r` | 6,480 | 8 | 3 | yes | 0 | 0 | 1.0% ×1.06 | 15.06% * | 139 (2.15%) | yes | yes |
| `n` | 5,783 | 0 | 0 | | 0 | 0 | 0.0% | 17.18% * | 3 (0.05%) | yes | **no** |
| `q` | 5,307 | 0 | 0 | | 0 | 0 | 1.1% ×0.06 | 0.00% | 0 | | yes |
| `t` | 5,039 | 4 | 1 | yes | 157 * | 94 * | 0.8% ×0.40 | 0.17% | 7 (0.14%) | yes | yes |
| `sh` | 4,212 | 0 | 0 | | 0 | 0 | 2.2% ×0.21 | 0.04% | 18 (0.43%) | | yes |
| `ii` | 4,036 | 0 | 0 | | 0 | 0 | 0.0% | 0.00% | 0 | | yes |
| `i` | 2,309 | 0 | 0 | | 0 | 0 | 0.1% | 0.02% | 0 | | yes |
| `s` | 2,226 | 0 | 3 | yes | 156 * | 0 | 4.1% ×3.11 | 2.41% * | 310 (13.93%) | yes | yes |
| `p` | 1,270 | 2 | 0 | yes | 37 * | 182 * | 0.1% ×0.18 | 0.08% | 2 (0.16%) | yes | yes |
| `m` | 921 | 4 | 1 | yes | 0 | 0 | 0.0% | 2.67% * | 6 (0.65%) | yes | yes |
| `cth` | 849 | 0 | 0 | | 0 | 0 | 0.2% ×0.13 | 0.01% | 3 (0.35%) | | yes |
| `ckh` | 834 | 0 | 0 | | 0 | 0 | 0.0% | 0.01% | 0 | | yes |
| `f` | 339 | 2 | 1 | yes | 0 | 14 * | 0.2% ×0.77 | 0.05% | 1 (0.29%) | yes | yes |
| `cph` | 185 | 0 | 0 | | 0 | 0 | 0.4% ×1.01 | 0.00% | 0 | | yes |
| `iii` | 168 | 0 | 0 | | 0 | 0 | 0.0% | 0.00% | 0 | | yes |

Four things that the table shows and the main number does not:

- **`a` stands on the wheel once** (in the 4th ring) and is a setting nowhere. When for W only the types are taken that stand in rings 2 and 4 at least twice (a variant I added), `a` drops out and T is 22 of 23 (p 0.0009%).
- **`n` is a setting only as a word ending** and is not on the wheel as a single sign.
- **`m`, `l`, `r` are in S only thanks to the word ending,** `k` and `f` only thanks to the beginning of a paragraph (`f` narrowly: 14 times at a threshold of 10).
- **Nine of the ten "agreements in neither set" are types that give agreement almost by construction** (`ii`, `iii`, `i`, `ckh`, `cth`, `cph`, `ch`, `sh`, `e`): they do not get to the edge of a word because they are chains and ligatures. The tenth is `q`. The section on the inventory and the competing explanation returns to this.

## Sensitivity to thresholds

A grid of 432 combinations: inventory from 50 / 100 / 200 / 500 occurrences, word ending 0.25 / 0.5 / 1 / 2%, before a line and paragraph 5 / 10 / 30, labels 3 / 5 / 10% and ratio 1.25 / 1.5 / 2.

- **p below 1% in 432 combinations of 432, for both nulls.**
- **The worst case:** exact null 0.17% and frequency-weighted null 0.16%, both with an inventory from 200 occurrences, word ending 0.25%, a threshold before a line and paragraph of 30 and labels 3% with a ratio of 1.25 (T = 18 of 21).
- T came out 18 of 20 (108 times), 18 of 21 (36 times), 19 of 21 (72 times), 20 of 23 (36 times), 21 of 23 (72 times), 21 of 24 (36 times), 22 of 24 (72 times).
- It is always the same signs that disagree: `a` and `n` in all 432 combinations, and in the 108 combinations with a threshold of 30 `f` is added to them (it stands before a paragraph only 14 times).
- By inventories: from 50 occurrences (24 types) exact null 0.005 to 0.032%; from 100 (23 types) 0.010 to 0.055%; from 200 (21 types) 0.037 to 0.17%; from 500 (20 types) 0.060%.

So the thresholds do not carry the result.

### What does carry it: the composition of the inventory (I added this)

The grid changes only the frequency threshold of the inventory, not what is counted as a type. Seven types of 23 are runs and ligatures (`ii`, `iii`, `ckh`, `cth`, `cph`, `ch`, `sh`), which agree "in neither set" and thereby make the exact null cheaper.

| inventory | T | exact null | frequency-weighted null |
|---|---|---|---|
| main (23 types) | 21 of 23 | 0.0098% | 0.0035% |
| without `ii`, `iii` and gallows with a bench (18 types) | 16 of 18 | 0.39% | 0.0075% |
| only single signs of the transcription, so also without `ch` and `sh` (16 types) | 14 of 16 | **2.7%** | 0.046% |

Among sixteen simple signs the agreement is 14 of 16 and the exact null gives it one time in thirty-seven. The frequency-weighted null stays small, because `e` and `q` are frequent and are not on the wheel. The main p of 0.0098% is thus to a large part about the chains and ligatures standing neither on the wheel nor at the edge; about simple signs the test says much less.

## Without one set and each set separately

| S | T | in common | exact null | by frequency |
|---|---|---|---|---|
| without "before a line" | 21 | 11 of 12 | 0.0098% | 0.0035% |
| without "before a paragraph" | 19 | 9 of 10 | 0.22% | 0.37% |
| without "beginning of a label" | 21 | 11 of 12 | 0.0098% | 0.0035% |
| without "end of a word" | 19 | 8 of 8 | 0.10% | 0.021% |
| only "before a line" | 16 | 5 of 5 | 2.4% | 1.7% |
| only "before a paragraph" | 15 | 4 of 4 | 5.6% | 0.26% |
| only "beginning of a label" | 13 | 2 of 2 | 26% | 91% |
| only "end of a word" | 17 | 7 of 8 | 1.9% | 9.0% |

- **Two sets are superfluous:** "before a line" and "beginning of a label" add to S no sign that would not be there from another set. The labels themselves say nothing about the wheel (26% and 91%).
- **The agreement is carried by "end of a word" and "before a paragraph" together:** the first supplies `l r m o`, the second `k f`. Each alone is weak (1.9 to 5.6% by the exact null), neither alone would be worth a finding.
- Each set separately is a subset of the wheel except `n`. That is the core of the observation and it holds; but the five "different places in the book" from the quotation in `remotefox_analyza_kola_pokusy.md` are in reality two independent supports, not five.

## The fifth set: a sign standing alone (only on the side)

At least 20 times, or in at least 1% of its occurrences: `o y d l r s`. Alone it gives T = 17 of 23 (6 of 6 in common; exact null 0.92%, by frequency 11%). Added to the four sets it changes nothing (T = 21, p 0.0098%), because all six signs are already in S. The tautology was thus not confirmed in the strong form: `k`, `t`, `p`, `m`, `f`, `a` stand alone on the wheel and in the text almost do not.

## Variants of W

| W | types | T | exact null | only on the wheel | only in S |
|---|---|---|---|---|---|
| main (rings 2 and 4) | 12 | 21 | 0.0098% | `a` | `n` |
| only the row (2nd ring) | 10 | 21 | 0.0058% | | `n s` |
| only the 4th ring | 11 | 20 | 0.055% | `a` | `n p` |
| with the single marks of the 1st and 3rd ring | 12 | 21 | 0.0098% | `a` | `n` |
| the same, a mark = one glyph (`sh` and `ch'` are added) | 14 | 19 | 0.25% | `a ch sh` | `n` |
| with the glyphs `aiin` and `ar` from the 4th ring | 14 | 21 | 0.0067% | `a ii` | |
| only types standing in rings 2 and 4 at least twice (I added this) | 11 | 22 | 0.0009% | | `n` |

- The row of seventeen alone is a clean subset of S (10 of 10), it lacks `s` and `n`.
- **Against the hypothesis:** the marks in the 1st and 3rd ring add nothing only because the definition "single sign = text of length 1" does not see `sh` (1st ring, 19th piece) and `ch'` (3rd ring, 23rd piece). Both are one glyph standing separately between words. When they are counted, the wheel carries `ch` and `sh`, that is exactly the signs about which the hypothesis says that they are not on the wheel; T falls to 19 and p rises to 0.25%. The sentence "`ch` and `sh` are not on the wheel" holds for the rings of signs, not for the folio.
- The patch from the quotation ("the wheel has `n`, only as the whole ending `aiin`") does not raise T: `n` is matched, but `ii` is added, which is not a setting (T stays 21).

## Negative checks: other lists of lone signs

Another list of signs standing alone substituted for W; S and the null the same. "Precision" is how many signs of the list are in S.

| list | types in G | T | in common | exact null | by frequency | only in the list | in S and not in the list |
|---|---|---|---|---|---|---|---|
| **f57v, rings 2 and 4** | 12 | 21 | 11 of 12 | 0.0098% | 0.0035% | `a` | `n` |
| (a) the column on f49v | 9 | 18 | 8 of 9 | 0.69% | 0.86% | `e` | `l n t m` |
| (b) the column on f66r | 10 | 19 | 9 of 10 | 0.22% | 0.18% | `sh` | `k n m` |
| (c) circular texts outside f57v | 10 | 15 | 7 of 10 | 14% | 26% | `a ch sh` | `n t p m f` |
| (d) all labels | 13 | 18 | 10 of 13 | 1.0% | 1.1% | `e q sh` | `n m` |
| (d′) labels without f49v, f66r and f57v (I added this) | 9 | 16 | 7 of 9 | 6.0% | 10% | `e q` | `n t p m f` |
| words of one glyph in paragraph text (I added this) | 17 | 18 | 12 of 17 | 0.46% | 0.30% | `e a ch sh cth` | |

The lists (c), (d) and (d′) contain signs that occurred once. With a threshold of "at least twice": f49v T 14 (19%), f66r T 16 (4.5%), circular texts T 16 (4.5%), all labels T 19 (0.28%), labels without the columns T 17 (0.92%; six signs `s o y l d r`, all in S).

- **f57v has the best agreement of all lists,** by two to six types, and its p is at least twenty times smaller.
- **Any list does not give an equally good agreement.** The lone signs in circular texts and in ordinary labels are `o y s r l d` and to them one to two each of `a`, `ch`, `sh`, `e`, `q`; gallows and `m` are not in them (except one `k` in each of the two lists). They do not stand out from chance (14% and 6%).
- **Two columns of marks do, however, give the agreement too** (f49v 0.69%, f66r 0.22%), with a precision of 8 of 9 and 9 of 10, so the same as the wheel (11 of 12). They differ from the wheel only in being shorter. So it is not f57v itself that is exceptional, but the three folios with lists of marks together: only they carry the gallows `p f t k` as separate signs. All three were chosen in advance as "rows of marks" and f66r is on one sheet with the wheel, so they are not independent checks.
- **Both columns also carry a sign that according to the hypothesis should not be a setting:** f49v four times `e`, f66r twice `sh`.

## The competing explanation: full letters against strokes and ligatures

The competitor says: the wheel lists the letters that are written as a whole, and outside them are strokes and ligatures (`e`, `i`, `ii`, `iii`, `ch`, `sh`, `n`, gallows with a bench), which stand inside words by the nature of the script. The agreement with word edges would then be a property of the script, not of the aid. I took the division from the assignment; the full letters are `o y a d l k r q t s p m f`.

| comparison | T | exact null |
|---|---|---|
| wheel against settings (the hypothesis) | 21 of 23 | 0.0098% |
| wheel against full letters (the competitor) | **22 of 23** | 0.0010% |
| settings against full letters | 20 of 23 | 0.059% |

The two divisions differ in only three signs, and that is where it is decided:

- `a`: a full letter, not a setting. On the wheel it **is** → for the competitor.
- `n`: a stroke with a tail, a setting. On the wheel it **is not** → for the competitor.
- `q`: a full letter, not a setting. On the wheel it **is not** → for the hypothesis.

**The number that decides between them** is the conditional agreement: does one division say something about the wheel that the other does not? Computed exactly (the size of the wheel is held inside both halves of the inventory given by the other division, otherwise drawn):

- settings in addition to letters: **p = 0.15**. The whole advantage of the hypothesis is one sign, `q`.
- letters in addition to settings: **p = 0.015**. The competitor's advantage is two signs, `a` and `n`.

The division into letters and strokes is, however, mine (and the assignment's) and for `a` it can also be written the other way round: `a` is a small arc with a stroke. When `a` is put among the strokes, it comes out the same: the wheel against letters 21 of 23, both conditional p 0.17, and they differ only in `n` (for the competitor) and `q` (for the hypothesis).

**From this data they cannot be told apart.** Two to three signs decide and the result depends on where `a` is placed. What the numbers can bear: the settings do not explain the wheel better than the plain "which signs are whole letters", and in the form of the division given by the assignment they explain it one sign worse. The agreement of the wheel with word edges is thus just as much a property of the script as a property of the aid.

What would decide, and is not here:

- **`q`.** It is the only sign where the hypothesis has the upper hand: a whole letter that stands almost always at the beginning of a word, and is missing on the wheel. The competitor has no reason for this, the hypothesis does (`q` "arises only inside a word", in `qo`). One sign, however, the test cannot bear.
- **Rare signs of the wheel.** In the 2nd ring 28 of 68 single signs are types outside the inventory (`v`, `x`, `c`, `I` and four signs written in the transcription `@169` to `@172`), in the 4th ring 6 of 28. In paragraph text `x` stands 22 times and `v` once. The wheel as an "alphabet of settings" would have to explain why seven of the seventeen places of the row carry settings that the book never uses; the wheel as a "list of letters" has the same difficulty only slightly smaller. The test over G does not see these signs at all.
- **Behaviour, not classification.** The hypothesis claims more than the competitor: that a sign at the edge governs what follows. That is I38, I42 and the seam, not this test; here only who stands where is measured.

## Limits

- **The inventory is small.** 23 types, of them 12 and 12; the agreement stands on eleven common signs and the difference between the readings on two to three.
- **The definitions arose after the observation.** The grid shows that the thresholds do not carry the result, but it does not check the choice of places that are counted as the "edge" (end of a word yes, beginning of a word no). If the beginning of a word were counted as an edge too, `q` would be a setting and the agreement would fall (I did not compute it).
- **The exact null takes all types as equally probable.** Seven compound types make it cheaper; among sixteen simple signs p is 2.7%.
- **The frequency-weighted null has a resolution of 0.0005%;** values below a hundredth of a percent are units of draws.
- **The four sets are not independent** (`y`, `d`, `s`, `t`, `p` are in two to three) and two of them add nothing.
- **The negative checks are short lists** (5 to 13 types) and two of them (f49v, f66r) are related to the wheel, not foreign.
- **Transcription.** `f` and `p` are two types according to the assignment; I read single signs from `data/f57v_prstence.tsv`, and that merges and splits shapes differently than they look on the scan (see `remotefox_analyza_kola_pokusy.md`, "The rings alternate").

## What is different from the assignment

- The definitions of G, W, S, T and both nulls are computed as they were given. The exact null is not an enumeration of subsets but a hypergeometric tail; it is the same number.
- The column `letter` is filled by the corpus only for words without noise in paragraph text; the counts before a line and a paragraph are thus from them.
- In addition I added: narrower inventories, W with a threshold of "at least twice", a variant of the marks of the 1st and 3rd ring by glyphs (because of `sh` and `ch'`), labels without the three folios with marks, a list of words of one glyph from the text and for all negative checks a threshold of "at least twice".
- A planted check with a known answer is not here: the test is counting over 23 types and its power is given by the exact null.

**Files:** `scripts/archive/analysis/wheel_alphabet.py`, `data/results/2026-10-06_wheel_alphabet/wheel_alphabet_run.txt`

Run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/wheel_alphabet.py > wheel_alphabet_run.txt`
