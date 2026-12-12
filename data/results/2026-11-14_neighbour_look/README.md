# 2026-11-14 neighbour_look

```toml
jmeno = "neighbour_look"
datum = 2026-11-14
co = "A view, not a measurement: every close neighbouring pair of words of six pages (the table `small_steps.py pairs` of 10 Nov) with the difference laid on the wheel f57v."
otazka = "When two neighbouring words differ little, does the piece by which they differ lie right next to each other on the wheel?"
mira = "Per pair: for a swap of a sign, whether both signs stand next to each other on some ring (across the boundary of an item, or inside one) and their places in the row of seventeen; for an added or removed piece, whether the piece with the neighbouring sign stands one after another on some ring. At the bottom the counts of pairs by that."
nula = "The same printout over the table of the same pages dealt anew (20 dealings, `small_steps.py pairs --deals`), counts per dealing."
kontrola = "none; planted text no"
skript = "scripts/analysis/kolo/neighbour_look.py"
commit = "see git log"
verdikt = "view without a verdict; by count nothing above the null, the test on 64 pairs has no power"
vysledek = "64 pairs (23 swaps, 41 added or removed pieces). A swap where both signs neighbour on a ring across the boundary of an item: text 10 of 23, dealt pages 2 to 11 of 12 to 32. An added or removed piece as a run across the boundary of an item: text 5 of 41, dealt 3 to 11 of 26 to 50."
fakta = ["I334"]
soubory = ["neighbour_look_run.txt", "near_pairs_six_pages.tsv", "near_pairs_six_pages_dealt20.tsv"]
data_v_gitu = true
vyplneno = "by hand (write-up, 14 Nov 2026)"
```

## What it is

A printout for the discussion of the evening of 14 Nov 2026 ([Peeling the envelope 2](../../../remotefox/remotefox_loupani_obalky_2.md)): babble as a general mechanism should be visible on words other than `qokeeody qokeody` too. The printout therefore takes neighbouring pairs of words that differ little and for each says where the piece by which they differ lies on the wheel. It is a view of words; the count at the bottom is only for order.

**Result:** by count nothing above the null (swaps across the boundary of an item 10 of 23 against 2 to 11 of 12 to 32 in the dealt pages; pieces 5 of 41 against 3 to 11 of 26 to 50). Undecided, a view without a verdict.

**Limits:** 64 pairs, the test has no strength; the vocabulary of a page gives the same, because dealt pages have the same words. Without a check with a planted text. f80r and f85r2 come from ZL, the other pages from RemoteFox's reading (the mark `(ZL)` on the line of the printout). The printout looks only for neighbourhood along a ring and places in the row of seventeen; `r4:2` is item 2 of ring 4 counted from zero, the places of the row are from 1.

**Files:**

- `neighbour_look_run.txt`: the printout, 64 pairs of the text and 20 rows of counts from the dealt pages.
- `near_pairs_six_pages.tsv`, `near_pairs_six_pages_dealt20.tsv`: input tables. They are not from here: they are copies of the output of the measurement of small steps of 10 Nov (`scripts/analysis/kolo/small_steps.py pairs` and `pairs --deals`) from the branch `kroky`, commits `a963e3de` and `d0cd1ff8`, which at the time of writing is not in `main`. The source of each page is in the header of the table.

Run (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/neighbour_look.py results/2026-11-14_neighbour_look/near_pairs_six_pages.tsv results/2026-11-14_neighbour_look/near_pairs_six_pages_dealt20.tsv`
