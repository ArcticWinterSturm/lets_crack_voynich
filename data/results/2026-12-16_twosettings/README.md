# Two separately set discs fail to improve coverage of word starts (I552)

```toml
datum = "2026-12-16"
jmeno = "twosettings"
rodina = "astra"
co = "Set two 17-place windows by the opening sign and allow a free plaintext letter for each of the next two initials."
otazka = "Does moving both windows with the opening sign improve held-out coverage over moving one?"
mira = "Number of compatible lines on five held-out folio folds, averaged over tied training optima."
nula = "Shuffle signs within page and base ending. Repeat the fit on 199 shuffled spoke layouts and all 24 sign assignments."
kontrola = "IT and agreement subset, planted writers, direct replay of all best settings and separate line-level fold scores."
skript = "data/results/2026-12-16_twosettings/setting.py"
verdikt = "no"
vysledek = "Two moving windows cover 321.3 of 750 ZL lines, one covers 322.7 and fixed windows cover 361.7. The small loss is unusual under sign shuffles."
fakta = ["I552"]
skripty = ["data/results/2026-12-16_twosettings/inputs.py", "data/results/2026-12-16_twosettings/reader.py", "data/results/2026-12-16_twosettings/setting.py", "data/results/2026-12-16_twosettings/diagnostics.py", "data/results/2026-12-16_twosettings/check.py", "data/results/2026-12-16_twosettings/explain.py"]
commit = "d7850286"
soubory = ["check.txt", "controls.tsv", "diagnostic_plan.md", "diagnostics.tsv", "extended.tsv", "fits.tsv", "inputs.txt", "layout.tsv", "limits.tsv", "lines.tsv", "models.tsv", "paths.tsv", "places.tsv", "plan.md", "reader.txt", "setting.txt", "setting_plan.md", "settings.tsv", "shuffles.tsv", "spokes.tsv", "summary.tsv", "windows.tsv", "writers.tsv"]
data_v_gitu = true
vyplneno = "16 Dec 2026"
```

**Moving both discs with the opening sign lost about 40 lines to keeping
both fixed.** This tests a particular reading of f57v. Each disc offers
17 places. A new plaintext letter can choose any of the 17 for each
output. We ask only whether we can get the initial of word two on one
disc and that of word three on the other. Even an impossible Latin
sequence is allowed. A match shows availability alone.

| Held-out lines covered | Fixed | One moves | Both move | Both minus one |
|---|---:|---:|---:|---:|
| ZL, 750 lines | 361.67 | 322.67 | 321.33 | −1.33 |
| IT, 785 lines | 378.17 | 343.33 | 342.67 | −0.67 |
| Agreement, 569 lines | 266.67 | 244.67 | 250.50 | +5.83 |

The same folio always stays together. Each of five folds (folio number
modulo five, fRos in fold zero) takes its turn as the test set. We
average test counts over all settings tied for the most training hits,
then add the five counts. These [scores](settings.tsv) are exploratory.
IT reads the same manuscript. The agreement sample requires both
readings to mark the same opening, the same written first word and
the same two CANON initials, two plain separators and no word-level
uncertainty flag or question mark in the first three words.

## What exactly moved?

Take the [68 spokes](spokes.tsv) of the row in the drawn setting of
`box.wheel.two_discs`. Read the unit under a spoke on each inscription
ring, using the toolkit's nearest unit within an item. A gap between
items cannot write. Fix those readings to the positions and count
positions when turning. This idealizes the uneven spacing on the scan.
See [I551](../2026-12-16_aim/README.md) for how that differs from turning
through a measured angle.

Choose any two different rings of 1, 3 and 4 in either order. For an
ordinary [A21](../2026-12-16_attached/README.md) opening with an extra
`y`, start each 17-place window anywhere. On `d`, `s` and `t` starts
the sign lies 12, 3 and 4 places before `y` in the same quarter. Shift
a moving window by that many places in its chosen direction. A fixed
one stays put. These directions, rings and starting places are fitted
across training lines. We omit `p` here because its place also reads
`f` in two quarters. Both choices of plaintext letter are free on every
line. There is no intervening change of state while spelling a word.

[All best full-sample settings](models.tsv) and [the actual windows](windows.tsv)
are available for inspection. For example, the best two-moving setting
uses ring 1 from place 25 and ring 3 from place 2 after `y`. After
`d` their starts are 37 and 58. This choice fits 333 of 750 when the
test lines are included in training. The table above measures transfer.

## An unusual difference has two sides

The [planned comparison](setting_plan.md) was both moving minus one.
On 337 of 750 sites the sign can be exchanged within the same page
and final CANON unit of the opening base. Leave all other sites in
place. The difference on ZL was higher than in all first 199 shuffles.
In an [extension](diagnostic_plan.md) to 1,999 including those 199,
31 reached or exceeded it. The observed loss of 1.33 is small compared
with a mean loss of 19.50 after shuffling.

Looking at [both scores](diagnostics.tsv) separately matters. One moving
disc scored 322.67 against a shuffle mean of 332.76. Two scored 321.33
against 313.26, with 310 of 1,999 shuffles reaching that score. Of the
[24 assignments](places.tsv) of the signs to their four places, the drawn
one ranked **last** for one moving disc, fourth for two and second for
the difference. On 107 of 199 [shuffled spoke layouts](layout.tsv)
two moving discs did at least as well as on f57v. The fixed reference
also falls below the shuffled mean, 361.67 against 375.33, with 114
of 199 layouts scoring higher. A favourable relative
contrast alone does not establish a working reader. The strict subset
does reverse the sign of the difference, still below the fixed score.

The [sixteen planted writers](writers.tsv) chose two moving discs
and sampled non-gap positions independently in each window. Both moving
recovered all 750 lines in training for every writer. On held-out
folios the two-disc advantage was positive for 14 writers and zero for
two. These are full-strength controls. We do not know how much real
plaintext, inaccurate spacing or a minority use would weaken the test.

## Could one letter choose both outputs?

This was the [first question](plan.md), before fitting sign-dependent
motion. Use **all 234** ZL ordinary `y` openings with a third word,
including misses of [I549](../2026-12-16_signs/README.md). There are
93 different pairs of initials. A fixed state with just 17 possible
outputs can cover at most 119 of these lines, even on an invented
wheel tailored to this text. Reaching 90% needs 70 distinct pairs.
In the stricter sample 17 cover at most 100 of 183, with 78 distinct
pairs observed. Merging `r` with `s` leaves both 17-pair bounds unchanged.
See [bounds for each sign](limits.tsv).

| Free choices after y | Best of 234 | Held out | Mean held out on shuffled spokes |
|---|---:|---:|---:|
| One letter in a single window | 45 | 40 | 35.14 |
| One letter, same copy of four for both discs | 64 | 64 | 54.14 |
| One letter, choose its copy on each disc | 107 | 97 | 103.39 |
| Two letters, one 17-place window per disc | 126 | 123.30 | 126.02 |
| Two letters, any copy on each disc | 158 | 158 | 158 |

For one shared letter, each disc starts anywhere and they can advance
together or against each other. In the best shared-copy example the
two one-based places add to 44 modulo 68 on rings 1 and 3.

| Opening | Word two | Word three | Places |
|---|---|---|---|
| [f1r.25](https://voynich.rfox.eu/site/g/i/data/scans/f1r.jpg.html#f1r.25.1) `ycheey` | `okeey` | `oky` | 31 + 13 |
| [f53v.12](https://voynich.rfox.eu/site/g/i/data/scans/f53v.jpg.html#f53v.12.1) `ycheey` | `kchy` | `oky` | 18 + 26 |

These examples were known before fitting. IT reads `okay` on f1r,
leaving the initial unchanged. [Every line and its possible spokes](paths.tsv)
shows why these examples alone are misleading. The best shared-copy
setting misses 170 lines. At the other extreme, with both choices
entirely free only the ring inventories matter. Every shuffled layout
reaches exactly 158. The [controls](summary.tsv) include both independent
shuffles of spokes and independent permutations of the four quarters
per ring. Reordering quarters preserves the choice among all copies
of a letter when each disc can take its own copy.

This rules out full coverage by these literal readers. A sign could
set the initial state of a mechanism that moves again for each plaintext
letter, changes rings, or copies parts of items. None of those possibilities
requires a later word initial to be under one of these spokes.

## Reproduce

From the repository root set `PYTHONPATH=scripts`. Run each Python
script here with `--out run` using the same output directory, in order.
NumPy and the project corpus and wheel are required.

1. `inputs.py` extracts [the sites](lines.tsv), the wheel and the bounds.
2. `reader.py` fits all five pair models and deals the two sets of controls.
3. `setting.py` fits the sign-dependent model, shuffles and artificial writers.
4. `diagnostics.py` repeats and extends the first shuffle sequence.
5. `check.py` replays the 75 optima, scores each fold directly from
   line membership and recovers a known counter-rotating writer.
6. `explain.py` exports the spoke choices and full-sample settings.

The first version of the shared-copy calculation moved the second disc
the wrong way at quarter boundaries in the reverse direction. Direct
replay caught it. The corrected calculation gives 64 instead of 56 on
ZL. The two-input sign experiment uses a separate calculation.
