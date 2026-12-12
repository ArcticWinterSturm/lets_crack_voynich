# The `a` sign family: the theory that `a` with strokes and an ending is one sign

> ?? **RemoteFox, hypothesis (9 Oct 2026):** `aiin` and `ain` are with high probability separate signs. The same goes for `air` and `aiir`. And `ar` on the fourth ring of the wheel is almost like a single sign.

Taken to its end, this is one family of signs: `a`, then zero to three strokes `i`, then one of four endings. The table says how many times each shape stands in the book (text as written, all kinds of places):

| ending | without `i` | `i` | `ii` | `iii` |
|---|---|---|---|---|
| `n` | `an` 121 | `ain` 1,689 | `aiin` 3,937 | `aiiin` 121 |
| `r` | `ar` 3,447 | `air` 595 | `aiir` 131 | `aiiir` 2 |
| `l` | `al` 3,219 | `ail` 32 | `aiil` 13 | `aiiil` 4 |
| `m` | `am` 806 | `aim` 47 | `aiim` 10 | – |

- **The table holds 96.3% of all `a` in the book** (14,174 of 14,715). After cleaning the text, and in each of the other four forms, 97.0%; for individual hands 94.0 to 97.4%.
- **Only some of the cells are full.** With the ending `n` the common shape is the one with strokes, with the endings `r`, `l` and `m` the one without strokes. There are seven common signs: `aiin`, `ar`, `al`, `ain`, `am`, `air` and, at a distance, `aiir`.
- **541 `a` remain outside the table:** before `s` 89, at the end of a word 82, before `d` 53, before `k` 38.

## Where these signs stand in a word

| sign | total | ends the word | the word itself |
|---|---|---|---|
| `aiin` | 3,937 | 3,892 | 504 |
| `ar` | 3,447 | 2,790 | 403 |
| `al` | 3,219 | 2,109 | 261 |
| `ain` | 1,689 | 1,661 | 113 |
| `am` | 806 | 777 | 86 |
| `air` | 595 | 473 | 84 |
| `aiir` | 131 | 117 | 29 |
| `an` | 121 | 117 | 5 |
| `aiiin` | 121 | 119 | 47 |

The shapes with `n` and `m` almost always end the word. `ar`, `al` and `air` also stand inside a word (`ar` 657 times, `al` 1,110 times, `air` 122 times).

## What would stop being a letter

- **`a`:** it almost never stands outside the table. A word ends in it 82 times out of 14,715, that is in 0.6% of cases.
- **`i`:** of 7,147 runs of strokes, 6,750 stand after `a` (94.4%).
- **`n`:** of 6,153 `n`, 6,015 stand after strokes (97.8%) and 121 right after `a`.
- **`m`:** of 1,064 `m`, 863 are in the table (81.1%); the rest is mostly `om` (173).

`r` and `l` stay letters: the table holds 55.2% of all `r` and 30.8% of all `l`, the rest stand after `o` and at the beginning of words.

## What speaks for it from the wheel

![The fourth ring of the wheel around aiin and around ar, the third ring around aiin and the column of signs of folio f66r around air](../../images/teorie/f66r_aiin_jeden_znak.jpg)

In the fourth ring of the wheel on f57v, `aiin` and `ar` stand among the individual signs, in the third `aiin` stands alone, and in the column of signs on folio f66r `air` stands ([wheel analysis](../../remotefox_abeceda.md#ain-air-aiin-aiir-as-one-sign)). So the scribe put them three times in a place where otherwise one sign stands. `al` and `am` do not stand on the wheel themselves.

## What is open

- **Are `ain` and `aiin` two signs, or one sign written two ways?** The ratio differs by hand: `ain` is, of the two shapes, 16% for hand 1, 39% for hand 2, 36% for hand 3, 14% for hand 4 and 18% for hand 5. The difference between them may to a large extent be the scribe's habit.
- **Is it a sign, or a fixed ending?** The counts say how firmly `a` with strokes and an ending holds together. Whether the scribe took it as one sign does not follow from them; only the wheel speaks to that.
- **`o` is bound almost as tightly.** The four most frequent continuations hold 83.5% for `a` and 72.2% for `o`. They differ in kind: after `a` stand only endings, after `o` mostly `k`, `l`, `t`, `r` and `d`, and a word ends in `o` 1,342 times (5.3%).
- **The interior set page by page (wheel configuration).** The number of `i` (I220) and the ending `n`/`r` (I239, weak) change with the page; in hands 2+3 rather by one setting (undecided).
- **An analogue after `e`.** The ending strokes `n`, `r`, `m` have a second form `b`, `s`, `g` after a run of `e` ([write-up](../../remotefox_abeceda.md#the-sign-b-is-probably-n-after-a-run-of-e), P51). Whether a run of `e` with an ending makes up the same family has not been counted.
- **The word decomposition the project measures with** takes `ain`, `aiin` and `ar` as a whole ending, but splits `air` and `aiir` into strokes and `r`. By this theory they should not be split.

## By hand

| hand | `a` | in the table | `ain` | `aiin` | `ar` | `al` | `am` | `air` | `aiir` |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3,119 | 94.6% | 238 | 1,251 | 581 | 465 | 181 | 91 | 25 |
| 2 | 3,930 | 97.4% | 600 | 944 | 1,021 | 868 | 188 | 109 | 20 |
| 3 | 5,498 | 97.3% | 774 | 1,384 | 1,221 | 1,217 | 306 | 281 | 48 |
| 4 | 1,728 | 94.0% | 44 | 267 | 504 | 556 | 103 | 92 | 30 |
| 5 | 288 | 94.1% | 12 | 53 | 59 | 101 | 23 | 16 | 7 |

Hand 1 writes mostly `aiin`, hands 2 and 3 have `ar` and `al` almost as often as `aiin`, hand 4 (rings and circles) writes `al` and `ar` most often.

It is counting, not a test: no null and no planted check. Nothing is merged, `i` and `ii` stay separate.

**Files:** `scripts/archive/analysis/a_family.py`, `data/results/2026-10-09_a_family/a_family_run.txt`, FAKTA P52
