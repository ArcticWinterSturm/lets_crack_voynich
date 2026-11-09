# The column of f66r as the setting of the beak (9 Nov 2026)

```toml
jmeno = "column_beak"
datum = 2026-11-09
co = "Sloupec f66r jako nastavení zobáčku na začátku řádku: šest ukazatelů (zobáčky r1, r3, r4 na řadu, nit na řadě, zobáčky r3, r4 na prstenec 1), chamtivý čtenář (`thread.greedy`, remízy lazy / row = A3), vydržení se dvěma svázanými stojícími disky (`moves.hold`), cíl = buňka; plant P-drž / P-volný a síla přes 10 semínek"
otazka = "Říká znak sloupce vedle řádku, kam míří zobáček na začátku řádku, a vydrží to nastavení do řádku dál než nastavení na jiné písmeno?"
mira = "Pořadí sloupce mezi cíli téže úrovně (18 písmen řady, 10 značek prstence 1) podle počtu slov, která nastavení od začátku řádku napíše; průměr přes řádky"
nula = "Cíle sloupce zamíchané mezi řádky, kterých se ukazatel týká (1 000 losů, síla 10 000)"
kontrola = "Plant P-drž prošel u 10 z 12 kombinací (ne 1:row, 3:lazy), s rozlišením 5: 4:lazy, 4:row, 5:lazy, 5:row, 6:lazy; síla přes 10 semínek 1,00 / 1,00 / 1,00 / 0,90 / 0,90"
skript = "scripts/analysis/kolo/four_discs.py column (plant, power, f66r), moduly scripts/box/wheel/thread.py a moves.py"
commit = "f2f5b642"
verdikt = "ne"
vysledek = "Sloupec nastavení zobáčku nenese: u všech pěti kombinací s verdiktem p zleva 0,36 / 0,83 / 0,50 / 0,58 / 0,36 při síle ≥ 0,8. Dvojice r1 + r3/r4 na rukopisu nevydrží u žádného cíle víc než 2–3 slova (plant 8+): disky se mezi slovy točí. Anomálie ř. 21 a 26. Varianta nit se hýbe (bod 7) běží"
fakta = []
data_v_gitu = true
vyplneno = "ručně (subagentka (a), 9. 11. 2026; zápis do FAKTA až po smyčce)"
```

Task `zadani_sloupec_zobacek` of 9 Nov 2026 (path (a) after his "nevím. asi oboje?") with its addenda of 18:24 and 19:01
and Fable's clarification of 19:05. The question: does the sign of the column beside a line of f66r tell where the
beak points at the start of the line? The reader knows the decomposition (greedy) and reads the setting from the
column. Measured is only how far into the line the setting holds while the two bound discs stand. The rule of turning
inside a line is not measured. Only the last layer: no letter, no key.

Text: his reading through `box.sources.page("f66r")` (`remotefox/cteni/f66r.txt`; `f66r.68` read as
`dolar,shy,do{r|s}`), line k+1 = locus `f66r.(50+k)`, line 5 = I290. Not `thread_extract.manuscript_lines`, which reads
`papir_prepis.txt` (there `f66r.68` is still one word). Bench gallows (`cth`, `ckh`, `cph`, `cfh`) are off the wheel
after `lavice_znak` (merged from `main` 19d19829): such words are cracks ("a sign off the wheel").

Script: `scripts/analysis/kolo/four_discs.py column` (plant, power, f66r). Components: `box.wheel.thread.greedy`
(the greedy reader, ties `lazy` or `row` = single letters from the row, A3), `box.wheel.moves.hold` (how far a
setting holds), `moves.POINTERS`, `moves.cell`, `moves.pinned_start`.

## Fixed before the run

- Six pointers: the beaks of r1, r3, r4 on the row; the thread on the row; the beaks of r3, r4 on ring 1. Any pair of
  discs of 1|2|3|4. The sign of the beak is checked against `geometry_vm.aim`.
- A target is a cell, from halfway across the gap to one neighbouring glyph to halfway across the other.
- Level of the row: 18 letters (16 by four copies, `f` quarters 1-2 and `p` 3-4 by two). Level of ring 1: 10 marks
  (`o d l r m f s y a k`). A letter holds as its best copy.
- Conversion of the signs: `c` = `e` (line 21), `@169;` = 169v (line 9), `@172;` = 172 (line 22), `@195;` = 172
  (line 25). `sh` (lines 4, 13) and `air` (line 11) are not on the row. On ring 1 only the marks of the sign count
  (`p`, `f` not merged; `air` is not `a`). Lines 28 and 30 have no sign.
- Lines with two signs (18, 24, 26, 29): the first sign by order is primary, the union is a secondary table.
- Statistic: the column's rank share among the targets of its level (0 = best, ties halved), averaged over lines.
  The null shuffles the column's targets among the lines the pointer concerns (1000 draws; the power run uses 10000).
- Resolution: the share of (line, target) pairs that hold the whole line. Above 0.7 there is no resolution.

## Plant and power (`plant_column_run.txt`, `power_column_run.txt`)

The plant uses the f66r layout: word lengths, about 4 % slips, no filler. P-hold sets the pointer on the line's sign
and lets the bound discs stand for the line. P-free has no relation to the column. P-hold passes (p < 0.01 from the
left, the mirror the same way, the reader returns the planted cuts for >= 0.94 of the words, P-free p > 0.05) for 10
of 12 combinations. It fails for `1:row` and `3:lazy`, which are without power. Five of the ten have no resolution
(P-free holds whole lines for > 0.7): `1:lazy`, `2:lazy`, `2:row`, `3:row`, `6:row`.

That leaves five combinations with a verdict. Power is the share of ten plant seeds that pass:

| combination | pointer | power | median p |
|---|---|---|---|
| `4:lazy` | thread on the row | 1.00 | 0.0001 |
| `4:row` | thread on the row | 1.00 | 0.0001 |
| `5:lazy` | beak of r3 on ring 1 | 1.00 | 0.0005 |
| `5:row` | beak of r3 on ring 1 | 0.90 | 0.0003 |
| `6:lazy` | beak of r4 on ring 1 | 0.90 | 0.0024 |

`moves.widest` had a bug: two states equal within the tolerance were both dropped. It is fixed in e1b11d17. The plant
and the power were rerun with a counter, and the old version differed in 0 calls.

## The manuscript (`f66r_column_run.txt`)

**Verdict: no.** For all five combinations with a verdict, the column does not beat the shuffled column (p from the
left 0.36, 0.83, 0.50, 0.58, 0.36). Power is >= 0.8 and resolution is <= 0.7 on the manuscript. The ten combinations
without resolution and the two without power are printed apart and not interpreted.

The verdict is on the joint hypothesis: the greedy reader together with the setting read from the column, with the
bound discs standing.

Where it breaks, in words:

- **Beaks on ring 1.** On the manuscript, r1 together with r3 or r4 do not stand for more than two or three words,
  whatever the target. The column holds 1.7-2.8 words on mean and the best target 2.1-3.3. The plant written by a
  standing pair held 8 or more.
  - The break is the beak itself (8-11 of 18 lines) or one disc taking a second item (r1, r3, r4).
  - Line 5 (sign `y`): under `6:lazy` the beak of r4 on `y` of ring 1 already misses the first word: `qokeeody` =
    `qok` (r1 `qokar` left) + `eeody` (r4 `oteeody` right) needs the beak 32 places of the row away. At the setting of
    its first four words (I290) the beak of r4 points into the cell of `dydas` on ring 1, not at a mark. Under `5:lazy`
    the beak of r3 on `y` holds 6 words and breaks at `okedy` (`dy` from r1 `dshdy`, r1 3.2 places off). So does every
    other mark.
- **Thread on the row, `lazy`.** The row is seldom forced (16 of 27 lines hold whole for the column), so most lines
  do not tell targets apart.
- **Thread on the row, `row`.** This is the test of identity of 8 Nov (L23): is the sign the first forced single
  letter of the row? A no is not a new finding.
  - The column holds 0 words on 12 of 27 lines (1, 2, 15, 16, 18, 19, 22, 23, 24, 25, 29, 32). In each of them the
    first word takes a single letter of the row that is not the sign: line 1 `pdaiin` = `p` + `daiin`, line 2
    `sair` = `sai` + `r`.
  - Fable predicted 0 on lines 1, 3, 6, 16, 18, 23, 24, 29, 32. Seven of the nine hold 0; lines 3 and 6 hold 3.

Anomalies, to form hypotheses from:

- **Line 26** (signs `l`+`r`): under `4:row` only `l` holds the whole line (11/11). Every other letter of the row
  breaks at the last word `rol`.
- **Line 21** (sign `c` = `e`): under `4:lazy` only `t` and `e` hold the whole line (11/11). Every other letter breaks
  at the first word `todeeey`.
- **Lines 5, 10, 17**: the row is never forced, every target holds.

New hypothesis: the discs on ring 1 and its neighbours turn between nearly every pair of words. A setting held for a
whole line fits the manuscript nowhere, while the plant shows that the measure would have seen one. If the column sets
anything, it is a relation that survives turning, not standing positions. That is point 7, the thread moving: only the
mutual angle of the pair is held. On lines 21 and 26 the column's letter is the row letter at which the line takes its
single letters while the row stands. Whether that recurs where the row stands is a separate test, not run here.

Tests: 5 combinations with a verdict, each from the left, with the mirror, the plant and the power. 10 combinations
printed without a verdict, 2 without power.
