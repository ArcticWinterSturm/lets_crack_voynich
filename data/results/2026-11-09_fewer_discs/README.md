# Fewer turning discs: can the state of the wheel be read from the text? (9 Nov 2026)

```toml
jmeno = "fewer_discs"
datum = 2026-11-09
co = "Méně otočných disků (`12|3|4`, `1|23|4`, `1|2|34`, srovnání `1|2|3|4` a `12|34`): líný čtenář nad chamtivým rozkladem (drž, toč nejméně disků nejmenším tahem), `box.wheel.moves.lazy_read`; plant P-krok (mezi slovy jeden disk o čtvrtku) a P-volný"
otazka = "Jde stav kola (který disk se mezi slovy otočil a o kolik) číst ze samotného textu, když se točí méně disků?"
mira = "Obnova zasazeného tahu po použitích disku (brána ≥ 0,8), čitelnost řádku, tahy na mezerách proti zlomům, velikosti tahů"
nula = "Slova zamíchaná v řádku, řádky zamíchané po stránce, slova rozdaná po stránce, oblouky pootočené po typech slov (200 losů)"
kontrola = "Plant P-krok pod 12|3|4 neprošel: obnova po zasazeném tahu 29/178 (lazy) a 64/157 (row, A3); P-volný prošel (čitelnost 0,048 / 0,024)"
skript = "scripts/analysis/kolo/four_discs.py lazy, modul scripts/box/wheel/moves.py"
commit = "b2bf1044"
verdikt = "kontrola neprošla"
vysledek = "Líný čtenář tahy nevrátí ani na zasazeném textu: jiná kopie téhož kusu na tomtéž disku je skoro vždy blíž než zasazená (ztráta ve velikosti tahu, ne v nehnutém disku). Rukopis neměřen. Bod 5 (sloupec pod třemi díly) běží dál"
fakta = []
data_v_gitu = true
vyplneno = "ručně (controller, 9. 11. 2026, z hlášení subagentky (b); zápis do FAKTA až po smyčce)"
```

Task: `zadani_mene_disku_2026-11-09`, path (b) of his answer "nevím. asi oboje?" (9 Nov ~18:05, controller's chat), with the
addendum after Fable's review (18:24) and its refinement (the gate counted by uses of a disc). Script:
`scripts/analysis/kolo/four_discs.py lazy`; reader: `box.wheel.moves.lazy_read`; ties: `box.wheel.thread.greedy`
(`ties=lazy` every tie, `ties=row` A3: single letters only from the row, after the greedy key).

**Status: the plant gate failed under both rules of ties. The manuscript (f66r, f58r) is not run: the brief says the measure
is rebuilt first, and the manuscript also waits for `lavice_znak`.**

## What was tested

The scribe sets three discs (`12|3|4`: ring 1 + ring 2, ring 3, ring 4 + centre) and between words turns exactly one disc by a
quarter (P-step: before word k disc k mod 3 turns +90, the others stand). He writes every word so that the greedy reader takes
it apart into the pieces he wrote (rejection). The lazy reader carries the state (per disc the interval of its position since
its last turn), holds while a tie fits, and otherwise turns the fewest discs by the least turn.

Gate (fixed before the run): on every word that uses disc d (not its first use in a line, every line starts from a drawn
setting), the reader's turn of d must hold the sum of the planted turns of d since its last use (no turn of d when the sum is
0), on >= 0.8 of these uses.

Plants: the word lengths of the 32 lines of f66r in his reading (`remotefox/cteni/f66r.txt` via `box.sources`), its 5
paragraphs, pieces per word as on f66r, 4 % slips, no filler. Seed 909. Nulls (200 draws each, the same code): words shuffled
in the line, lines shuffled on the page, words dealt over the page, arcs turned by word type.

## Results

Gate on P-step, `12|3|4` from the left:

| ties | uses | recovered | after a planted turn | of them recovered | disc turned, reader moved nothing | reader moved another disc | right disc, wrong size | disc stood, reader turned it |
|---|---|---|---|---|---|---|---|---|
| lazy | 520 | 277 (0.53) | 178 | 29 (0.16) | 17 | 34 | 98 | 94 |
| row (A3) | 475 | 346 (0.73) | 157 | 64 (0.41) | 5 | 10 | 78 | 36 |

Both below 0.8. The loss is not "the reader moved nothing" (3 % and 1 %), it is the size of the turn and turns of a disc
that stood: the reader picks the tie that needs the smallest turn, and another copy of the same piece (a homophone item on the
same disc) is nearly always nearer than the planted one. Once it has taken the wrong item, its interval on that disc is wrong
and the next uses fail too.

Without the reader's choice (diagnostic): of the uses after a planted turn, the turns of that disc alone that read the word
contain the planted turn and no turn does not read it: lazy 0.25, row 0.53; the planted turn is not in the set at all: lazy
0.70, row 0.42 (the state is already wrong, or another disc must turn too).

Readable (held, the fitting ties within one place of the row of each other), `12|3|4` left:

| ties | P-step | nulls (within line / lines / dealt / turned) | P-free |
|---|---|---|---|
| lazy | 0.239 | 0.121 / 0.225 / 0.048 / 0.059 | 0.048 |
| row | 0.280 | 0.114 / 0.273 / 0.024 / 0.087 | 0.024 |

Readability sees the continuity of the plant (p 0.005 against every null that breaks the line); it does not tell the
groupings apart: under `ties=lazy` the three groupings read 0.235 / 0.239 / 0.239 (1|2|34, 1|23|4, 12|3|4), so the tool check
"the planted grouping reads most" fails; under `ties=row` it holds (0.197 / 0.218 / 0.280).

Turn sizes without the reader's choice have no power even on P-step: at the spaces, "a quarter of disc 1 alone reads the next
word" (row 0.230, lazy 0.241) is as frequent as "no turn" (0.226, 0.171) and "the neighbouring place" (0.230, 0.230). A quarter
is never singled out against the other sizes, only the line against the shuffled line. So turn sizes on the manuscript would be
without power.

P-free (every disc a new position before every word): readable falls (0.048 and 0.024), no window above the dealt or turned
null at p < 0.01, as required.

Line breaks on P-step (every planted line starts from a drawn setting): no turn reads the first word of a line in 0.96 (lazy)
and 0.93 (row) of the breaks, against 0.74 and 0.70 at spaces.

## An example (P-step, row, line 5, `12|3|4`)

Planted: before word k disc k mod 3 turns a quarter (17 places of the row). The reader:

- word 3 `aralararram` = `aralarar` (centre, whole) + `ram` (centre `otodaram`, right): disc 3 turns +16.8 places. Right.
- word 6 `daarkaldyv`: disc 3 turns +17.0 places. Right.
- word 7 `arkaldytyv` = `arkaldy` + `ty` (r1 `yty`, right) + `v` (row): disc 1 turns +16.7 places. Right.
- word 8 `ytydar` = `yty` (r1) + `dar` (r3 `daro`, left): since its last use (word 1, `otey` of r3) disc 2 got three
  quarters (k = 1, 4, 7), together -17 places; the reader turns it +6.4 places, onto the `dar` nearest to where it stood.
  Wrong size.

## Predictions against the result

- Opus 18:11: P-step passes. No.
- Opus 18:24: recovery by uses about 0.6, the loss mostly "the disc turned, the reader moved nothing". Recovery 0.53 / 0.73;
  the loss is in the size and in turns of a disc that stood, not in "moved nothing".
- Fable: the reader returns the planted disc and quarter at fewer than 0.5 of the gaps. After a planted turn 0.16 (lazy) and
  0.41 (row): yes.

## Files

- `plant_lazy_run.txt`: both plants, ties lazy (35 min on x86, one process).
- `plant_lazy_row_run.txt`: both plants, ties row (A3).
- `f66r_lazy_run.txt`, `f58r_lazy_run.txt`: not run (the gate failed; `lavice_znak` not merged).

Run from data/: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/four_discs.py lazy --plant both --rule row > results/2026-11-09_fewer_discs/plant_lazy_row_run.txt`
